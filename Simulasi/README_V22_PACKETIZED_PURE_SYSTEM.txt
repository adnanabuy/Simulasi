V22 Packetized Pure-System Bundle

Purpose
- Move from V21 raw file one-shot to a proper packetized one-shot model.
- The design goal is exact payload recovery, not endless moving plots.
- Graphics may stop when the finite payload finishes. That is normal.

What is included
- capstone_v22_packetized_pure_system.grc : scaffold derived from V21
- kyber_ofdm_session_v22_oqs.json : real OQS session (ML-KEM-512) copied from validated session
- tools/frame_builder_v22.py : EPB code for TX packet framing
- tools/frame_parser_v22.py : EPB code for RX packet parsing
- tools/check_session_v22.py : quick validator for the OQS session JSON
- tools/compare_payloads_v22.py : compare TX and RX payload files
- payload_samples/sample_text_payload.txt : sample finite payload

Packet model
- Frame 0  : 16-bit sync word
- Frame 1  : upper 16 bits of file length (bytes)
- Frame 2  : lower 16 bits of file length (bytes)
- Frames 3+: 16-bit payload frames

TX chain target
File Source(byte, Repeat=No)
-> Repack Bits (8 to 1)
-> frame_builder_v22 (EPB)
-> crc8_append_v19
-> polar_encode_v19
-> pad48_v19
-> bits_to_bpsk_v19
-> oqs scrambler
-> OFDM chain

RX chain target
OFDM chain
-> oqs descrambler
-> bpsk_hard_bits_v19
-> unpad48_v19
-> polar_decode_v19
-> crc8_check_v19
-> gate/pass only CRC-good frames
-> frame_parser_v22 (EPB)
-> Repack Bits (1 to 8)
-> File Sink

Important
- The provided .grc is a scaffold, not a verified final runtime build.
- Use the two EPB helper files to replace the raw file framing logic from V21.
- In pure one-shot mode, plots stopping after the file ends is expected.
- The success criterion is exact file recovery, not continuous graphics.

Recommended channel settings for first validation
- noise_voltage = 0
- frequency_offset = 0
- epsilon = 1
- taps = [1]

How to validate
1) Run session check:
   bash run_check_v22.sh
2) Open GRC scaffold:
   gnuradio-companion capstone_v22_packetized_pure_system.grc
3) Insert frame_builder_v22 on TX side and frame_parser_v22 on RX side.
4) Run the flowgraph on a small payload.
5) Compare payloads:
   python3 tools/compare_payloads_v22.py payload_samples/sample_text_payload.txt payload_rx_output_v22.bin

Expected success
- prefix_match = True
- lengths match
- no first difference
