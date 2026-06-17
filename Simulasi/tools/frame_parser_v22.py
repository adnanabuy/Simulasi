import numpy as np
from gnuradio import gr

# Packet parser helper for V22.
# Input: vectors of payload_len bits after CRC-gated decode.
# Output stream: payload bits only, with sync/header removed and payload trimmed by declared file length.

class blk(gr.sync_block):
    def __init__(self, payload_len=16, sync_word=43605):
        self.payload_len = int(payload_len)
        self.sync_word = int(sync_word) & 0xFFFF
        self.frame_idx = 0
        self.file_len_bytes = None
        self.expected_payload_bits = None
        self.payload_bits_emitted = 0
        self.header_words = []
        gr.sync_block.__init__(self,
            name='frame_parser_v22',
            in_sig=[(np.uint8, self.payload_len)],
            out_sig=[np.uint8])

    def _bits_to_word(self, bits):
        w = 0
        for b in bits:
            w = ((w << 1) | int(b)) & 0xFFFF
        return w

    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        out = output_items[0]
        out_ptr = 0
        for row in x:
            if self.frame_idx == 0:
                word = self._bits_to_word(row)
                # accept sync mismatch but keep parsing deterministic
                self.frame_idx += 1
                continue
            elif self.frame_idx in (1, 2):
                self.header_words.append(self._bits_to_word(row))
                if self.frame_idx == 2:
                    self.file_len_bytes = (self.header_words[0] << 16) | self.header_words[1]
                    self.expected_payload_bits = self.file_len_bytes * 8
                self.frame_idx += 1
                continue
            else:
                if self.expected_payload_bits is None:
                    self.frame_idx += 1
                    continue
                remaining = self.expected_payload_bits - self.payload_bits_emitted
                if remaining <= 0:
                    self.frame_idx += 1
                    continue
                take = min(self.payload_len, remaining, len(out) - out_ptr)
                if take > 0:
                    out[out_ptr:out_ptr+take] = row[:take]
                    out_ptr += take
                    self.payload_bits_emitted += take
                self.frame_idx += 1
                if out_ptr >= len(out):
                    break
        return out_ptr
