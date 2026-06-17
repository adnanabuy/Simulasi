#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Capstone V22 Packetized Pure System
# Author: OpenAI
# GNU Radio version: 3.10.9.2

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio import blocks
import pmt
from gnuradio import channels
from gnuradio.filter import firdes
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import capstone_v22_packetized_pure_system_epy_add_cp_v18 as epy_add_cp_v18  # embedded python block
import capstone_v22_packetized_pure_system_epy_bits_to_bpsk_v19 as epy_bits_to_bpsk_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_bits_to_bytes_v21 as epy_bits_to_bytes_v21  # embedded python block
import capstone_v22_packetized_pure_system_epy_bpsk_hard_bits_v19 as epy_bpsk_hard_bits_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_bytes_to_bits_v21 as epy_bytes_to_bits_v21  # embedded python block
import capstone_v22_packetized_pure_system_epy_crc8_append_v19 as epy_crc8_append_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_crc8_check_v19 as epy_crc8_check_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_fft64_v18 as epy_fft64_v18  # embedded python block
import capstone_v22_packetized_pure_system_epy_ifft64_v18 as epy_ifft64_v18  # embedded python block
import capstone_v22_packetized_pure_system_epy_ofdm_carrier_allocator_v18 as epy_ofdm_carrier_allocator_v18  # embedded python block
import capstone_v22_packetized_pure_system_epy_ofdm_data_extractor_v18 as epy_ofdm_data_extractor_v18  # embedded python block
import capstone_v22_packetized_pure_system_epy_oqs_v18_descrambler as epy_oqs_v18_descrambler  # embedded python block
import capstone_v22_packetized_pure_system_epy_oqs_v18_scrambler as epy_oqs_v18_scrambler  # embedded python block
import capstone_v22_packetized_pure_system_epy_pad48_v19 as epy_pad48_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_payload_activity_orig_v19_9 as epy_payload_activity_orig_v19_9  # embedded python block
import capstone_v22_packetized_pure_system_epy_payload_activity_rec_v19_9 as epy_payload_activity_rec_v19_9  # embedded python block
import capstone_v22_packetized_pure_system_epy_polar_decode_v19 as epy_polar_decode_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_polar_encode_v19 as epy_polar_encode_v19  # embedded python block
import capstone_v22_packetized_pure_system_epy_remove_cp_v18 as epy_remove_cp_v18  # embedded python block
import capstone_v22_packetized_pure_system_epy_unpad48_v19 as epy_unpad48_v19  # embedded python block
import sip



class capstone_v22_packetized_pure_system(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Capstone V22 Packetized Pure System", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Capstone V22 Packetized Pure System")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "capstone_v22_packetized_pure_system")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)

        ##################################################
        # Variables
        ##################################################
        self.tx_bits = tx_bits = 48
        self.payload_rate = payload_rate = 4096
        self.payload_len = payload_len = 16
        self.subcarrier_rate = subcarrier_rate = int(payload_rate*tx_bits/payload_len)
        self.waveform_rate = waveform_rate = 8000
        self.taps = taps = [(1+0j)]
        self.session_json = session_json = 'kyber_ofdm_session_v22_oqs.json'
        self.samp_rate = samp_rate = subcarrier_rate
        self.polar_n = polar_n = 32
        self.output_payload_file = output_payload_file = 'payload_rx_output_v22.bin'
        self.noise_voltage = noise_voltage = 0.0
        self.noise_seed = noise_seed = 12345
        self.n_subcarriers = n_subcarriers = 48
        self.input_payload_file = input_payload_file = 'payload_samples/sample_text_payload.txt'
        self.header_bits = header_bits = 32
        self.frequency_offset = frequency_offset = 0.0
        self.frame_sync_word = frame_sync_word = 43605
        self.fft_len = fft_len = 64
        self.epsilon = epsilon = 1.0
        self.data_carriers = data_carriers = [-26,-25,-24,-23,-22,-20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]
        self.crc_len = crc_len = 8
        self.cp_len = cp_len = 16

        ##################################################
        # Blocks
        ##################################################

        self.qtgui_time_sink_waveform = qtgui.time_sink_c(
            128, #size
            waveform_rate, #samp_rate
            'V19.5 OFDM Time-Domain Waveform (TX vs RX)', #name
            2, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_waveform.set_update_time(0.02)
        self.qtgui_time_sink_waveform.set_y_axis(-1, 1)

        self.qtgui_time_sink_waveform.set_y_label('Amplitude', "")

        self.qtgui_time_sink_waveform.enable_tags(True)
        self.qtgui_time_sink_waveform.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_waveform.enable_autoscale(False)
        self.qtgui_time_sink_waveform.enable_grid(True)
        self.qtgui_time_sink_waveform.enable_axis_labels(True)
        self.qtgui_time_sink_waveform.enable_control_panel(False)
        self.qtgui_time_sink_waveform.enable_stem_plot(False)


        labels = ['TX waveform', 'RX waveform', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(4):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_waveform.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_waveform.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_waveform.set_line_label(i, labels[i])
            self.qtgui_time_sink_waveform.set_line_width(i, widths[i])
            self.qtgui_time_sink_waveform.set_line_color(i, colors[i])
            self.qtgui_time_sink_waveform.set_line_style(i, styles[i])
            self.qtgui_time_sink_waveform.set_line_marker(i, markers[i])
            self.qtgui_time_sink_waveform.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_waveform_win = sip.wrapinstance(self.qtgui_time_sink_waveform.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_waveform_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_time_sink_subcarriers = qtgui.time_sink_f(
            128, #size
            samp_rate, #samp_rate
            'V19.5 Subcarriers (Original -> Scrambled -> Restored)', #name
            3, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_subcarriers.set_update_time(0.02)
        self.qtgui_time_sink_subcarriers.set_y_axis(-1, 1)

        self.qtgui_time_sink_subcarriers.set_y_label('Amplitude', "")

        self.qtgui_time_sink_subcarriers.enable_tags(True)
        self.qtgui_time_sink_subcarriers.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_subcarriers.enable_autoscale(True)
        self.qtgui_time_sink_subcarriers.enable_grid(True)
        self.qtgui_time_sink_subcarriers.enable_axis_labels(True)
        self.qtgui_time_sink_subcarriers.enable_control_panel(False)
        self.qtgui_time_sink_subcarriers.enable_stem_plot(False)


        labels = ['Original (logical order)', 'Scrambled (physical order)', 'Restored (logical order)', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(3):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_subcarriers.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_subcarriers.set_line_label(i, labels[i])
            self.qtgui_time_sink_subcarriers.set_line_width(i, widths[i])
            self.qtgui_time_sink_subcarriers.set_line_color(i, colors[i])
            self.qtgui_time_sink_subcarriers.set_line_style(i, styles[i])
            self.qtgui_time_sink_subcarriers.set_line_marker(i, markers[i])
            self.qtgui_time_sink_subcarriers.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_subcarriers_win = sip.wrapinstance(self.qtgui_time_sink_subcarriers.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_subcarriers_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_time_sink_payload_crc = qtgui.time_sink_f(
            128, #size
            200, #samp_rate
            'Payload Activity & CRC Health (Pure System)', #name
            3, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_payload_crc.set_update_time(0.02)
        self.qtgui_time_sink_payload_crc.set_y_axis(-1, 1)

        self.qtgui_time_sink_payload_crc.set_y_label('Amplitude', "")

        self.qtgui_time_sink_payload_crc.enable_tags(True)
        self.qtgui_time_sink_payload_crc.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_payload_crc.enable_autoscale(True)
        self.qtgui_time_sink_payload_crc.enable_grid(True)
        self.qtgui_time_sink_payload_crc.enable_axis_labels(True)
        self.qtgui_time_sink_payload_crc.enable_control_panel(False)
        self.qtgui_time_sink_payload_crc.enable_stem_plot(False)


        labels = ['Original payload activity', 'Recovered payload activity', 'CRC status (1 = ok)', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(3):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_payload_crc.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_payload_crc.set_line_label(i, labels[i])
            self.qtgui_time_sink_payload_crc.set_line_width(i, widths[i])
            self.qtgui_time_sink_payload_crc.set_line_color(i, colors[i])
            self.qtgui_time_sink_payload_crc.set_line_style(i, styles[i])
            self.qtgui_time_sink_payload_crc.set_line_marker(i, markers[i])
            self.qtgui_time_sink_payload_crc.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_payload_crc_win = sip.wrapinstance(self.qtgui_time_sink_payload_crc.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_payload_crc_win, 1, 1, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_freq_sink_txrx = qtgui.freq_sink_c(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            waveform_rate, #bw
            'V19.5 OFDM Spectrum (TX vs RX)', #name
            2,
            None # parent
        )
        self.qtgui_freq_sink_txrx.set_update_time(0.05)
        self.qtgui_freq_sink_txrx.set_y_axis((-140), 10)
        self.qtgui_freq_sink_txrx.set_y_label('Relative Gain', 'dB')
        self.qtgui_freq_sink_txrx.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.qtgui_freq_sink_txrx.enable_autoscale(True)
        self.qtgui_freq_sink_txrx.enable_grid(True)
        self.qtgui_freq_sink_txrx.set_fft_average(0.1)
        self.qtgui_freq_sink_txrx.enable_axis_labels(True)
        self.qtgui_freq_sink_txrx.enable_control_panel(False)
        self.qtgui_freq_sink_txrx.set_fft_window_normalized(False)



        labels = ['TX waveform', 'RX waveform', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(2):
            if len(labels[i]) == 0:
                self.qtgui_freq_sink_txrx.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_freq_sink_txrx.set_line_label(i, labels[i])
            self.qtgui_freq_sink_txrx.set_line_width(i, widths[i])
            self.qtgui_freq_sink_txrx.set_line_color(i, colors[i])
            self.qtgui_freq_sink_txrx.set_line_alpha(i, alphas[i])

        self._qtgui_freq_sink_txrx_win = sip.wrapinstance(self.qtgui_freq_sink_txrx.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_freq_sink_txrx_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.epy_unpad48_v19 = epy_unpad48_v19.blk(polar_n=polar_n, tx_bits=tx_bits)
        self.epy_remove_cp_v18 = epy_remove_cp_v18.blk(fft_len=fft_len, cp_len=cp_len)
        self.epy_polar_encode_v19 = epy_polar_encode_v19.blk(info_len=(payload_len+crc_len), polar_n=polar_n)
        self.epy_polar_decode_v19 = epy_polar_decode_v19.blk(info_len=(payload_len+crc_len), polar_n=polar_n)
        self.epy_payload_activity_rec_v19_9 = epy_payload_activity_rec_v19_9.blk(n_bits=payload_len)
        self.epy_payload_activity_orig_v19_9 = epy_payload_activity_orig_v19_9.blk(n_bits=payload_len)
        self.epy_pad48_v19 = epy_pad48_v19.blk(polar_n=polar_n, tx_bits=tx_bits)
        self.epy_oqs_v18_scrambler = epy_oqs_v18_scrambler.blk(n_subcarriers=n_subcarriers, session_json=session_json)
        self.epy_oqs_v18_descrambler = epy_oqs_v18_descrambler.blk(n_subcarriers=n_subcarriers, session_json=session_json)
        self.epy_ofdm_data_extractor_v18 = epy_ofdm_data_extractor_v18.blk(fft_len=fft_len, data_carriers=data_carriers)
        self.epy_ofdm_carrier_allocator_v18 = epy_ofdm_carrier_allocator_v18.blk(fft_len=fft_len, data_carriers=data_carriers)
        self.epy_ifft64_v18 = epy_ifft64_v18.blk(fft_len=fft_len)
        self.epy_fft64_v18 = epy_fft64_v18.blk(fft_len=fft_len)
        self.epy_crc8_check_v19 = epy_crc8_check_v19.blk(payload_len=payload_len, crc_len=crc_len)
        self.epy_crc8_append_v19 = epy_crc8_append_v19.blk(payload_len=payload_len, crc_len=crc_len)
        self.epy_bytes_to_bits_v21 = epy_bytes_to_bits_v21.blk()
        self.epy_bpsk_hard_bits_v19 = epy_bpsk_hard_bits_v19.blk(tx_bits=tx_bits)
        self.epy_bits_to_bytes_v21 = epy_bits_to_bytes_v21.blk()
        self.epy_bits_to_bpsk_v19 = epy_bits_to_bpsk_v19.blk(tx_bits=tx_bits)
        self.epy_add_cp_v18 = epy_add_cp_v18.blk(fft_len=fft_len, cp_len=cp_len)
        self.channels_channel_model_0 = channels.channel_model(
            noise_voltage=noise_voltage,
            frequency_offset=0.0,
            epsilon=epsilon,
            taps=taps,
            noise_seed=0,
            block_tags=False)
        self.blocks_vector_to_stream_txwave = blocks.vector_to_stream(gr.sizeof_gr_complex*1, ((fft_len+cp_len)))
        self.blocks_vector_to_stream_scrambled = blocks.vector_to_stream(gr.sizeof_gr_complex*1, n_subcarriers)
        self.blocks_vector_to_stream_restored = blocks.vector_to_stream(gr.sizeof_gr_complex*1, n_subcarriers)
        self.blocks_vector_to_stream_payload_rx = blocks.vector_to_stream(gr.sizeof_char*1, payload_len)
        self.blocks_vector_to_stream_original = blocks.vector_to_stream(gr.sizeof_gr_complex*1, n_subcarriers)
        self.blocks_throttle_payload_bytes = blocks.throttle( gr.sizeof_char*1, samp_rate, False, 0 if "auto" == "auto" else max( int(float(0.1) * samp_rate) if "auto" == "time" else int(0.1), 1) )
        self.blocks_stream_to_vector_rxwave = blocks.stream_to_vector(gr.sizeof_gr_complex*1, ((fft_len+cp_len)))
        self.blocks_stream_to_vector_payload = blocks.stream_to_vector(gr.sizeof_char*1, payload_len)
        self.blocks_file_source_payload = blocks.file_source(gr.sizeof_char*1, input_payload_file, False, 0, 0)
        self.blocks_file_source_payload.set_begin_tag(pmt.PMT_NIL)
        self.blocks_file_sink_payload_rx = blocks.file_sink(gr.sizeof_char*1, output_payload_file, False)
        self.blocks_file_sink_payload_rx.set_unbuffered(False)
        self.blocks_complex_to_real_scrambled = blocks.complex_to_real(1)
        self.blocks_complex_to_real_restored = blocks.complex_to_real(1)
        self.blocks_complex_to_real_original = blocks.complex_to_real(1)


        ##################################################
        # Connections
        ##################################################
        self.connect((self.blocks_complex_to_real_original, 0), (self.qtgui_time_sink_subcarriers, 0))
        self.connect((self.blocks_complex_to_real_restored, 0), (self.qtgui_time_sink_subcarriers, 2))
        self.connect((self.blocks_complex_to_real_scrambled, 0), (self.qtgui_time_sink_subcarriers, 1))
        self.connect((self.blocks_file_source_payload, 0), (self.blocks_throttle_payload_bytes, 0))
        self.connect((self.blocks_stream_to_vector_payload, 0), (self.epy_crc8_append_v19, 0))
        self.connect((self.blocks_stream_to_vector_payload, 0), (self.epy_payload_activity_orig_v19_9, 0))
        self.connect((self.blocks_stream_to_vector_rxwave, 0), (self.epy_remove_cp_v18, 0))
        self.connect((self.blocks_throttle_payload_bytes, 0), (self.epy_bytes_to_bits_v21, 0))
        self.connect((self.blocks_vector_to_stream_original, 0), (self.blocks_complex_to_real_original, 0))
        self.connect((self.blocks_vector_to_stream_payload_rx, 0), (self.epy_bits_to_bytes_v21, 0))
        self.connect((self.blocks_vector_to_stream_restored, 0), (self.blocks_complex_to_real_restored, 0))
        self.connect((self.blocks_vector_to_stream_scrambled, 0), (self.blocks_complex_to_real_scrambled, 0))
        self.connect((self.blocks_vector_to_stream_txwave, 0), (self.channels_channel_model_0, 0))
        self.connect((self.blocks_vector_to_stream_txwave, 0), (self.qtgui_freq_sink_txrx, 0))
        self.connect((self.blocks_vector_to_stream_txwave, 0), (self.qtgui_time_sink_waveform, 0))
        self.connect((self.channels_channel_model_0, 0), (self.blocks_stream_to_vector_rxwave, 0))
        self.connect((self.channels_channel_model_0, 0), (self.qtgui_freq_sink_txrx, 1))
        self.connect((self.channels_channel_model_0, 0), (self.qtgui_time_sink_waveform, 1))
        self.connect((self.epy_add_cp_v18, 0), (self.blocks_vector_to_stream_txwave, 0))
        self.connect((self.epy_bits_to_bpsk_v19, 0), (self.blocks_vector_to_stream_original, 0))
        self.connect((self.epy_bits_to_bpsk_v19, 0), (self.epy_oqs_v18_scrambler, 0))
        self.connect((self.epy_bits_to_bytes_v21, 0), (self.blocks_file_sink_payload_rx, 0))
        self.connect((self.epy_bpsk_hard_bits_v19, 0), (self.epy_unpad48_v19, 0))
        self.connect((self.epy_bytes_to_bits_v21, 0), (self.blocks_stream_to_vector_payload, 0))
        self.connect((self.epy_crc8_append_v19, 0), (self.epy_polar_encode_v19, 0))
        self.connect((self.epy_crc8_check_v19, 0), (self.blocks_vector_to_stream_payload_rx, 0))
        self.connect((self.epy_crc8_check_v19, 0), (self.epy_payload_activity_rec_v19_9, 0))
        self.connect((self.epy_crc8_check_v19, 1), (self.qtgui_time_sink_payload_crc, 2))
        self.connect((self.epy_fft64_v18, 0), (self.epy_ofdm_data_extractor_v18, 0))
        self.connect((self.epy_ifft64_v18, 0), (self.epy_add_cp_v18, 0))
        self.connect((self.epy_ofdm_carrier_allocator_v18, 0), (self.epy_ifft64_v18, 0))
        self.connect((self.epy_ofdm_data_extractor_v18, 0), (self.epy_oqs_v18_descrambler, 0))
        self.connect((self.epy_oqs_v18_descrambler, 0), (self.blocks_vector_to_stream_restored, 0))
        self.connect((self.epy_oqs_v18_descrambler, 0), (self.epy_bpsk_hard_bits_v19, 0))
        self.connect((self.epy_oqs_v18_scrambler, 0), (self.blocks_vector_to_stream_scrambled, 0))
        self.connect((self.epy_oqs_v18_scrambler, 0), (self.epy_ofdm_carrier_allocator_v18, 0))
        self.connect((self.epy_pad48_v19, 0), (self.epy_bits_to_bpsk_v19, 0))
        self.connect((self.epy_payload_activity_orig_v19_9, 0), (self.qtgui_time_sink_payload_crc, 0))
        self.connect((self.epy_payload_activity_rec_v19_9, 0), (self.qtgui_time_sink_payload_crc, 1))
        self.connect((self.epy_polar_decode_v19, 0), (self.epy_crc8_check_v19, 0))
        self.connect((self.epy_polar_encode_v19, 0), (self.epy_pad48_v19, 0))
        self.connect((self.epy_remove_cp_v18, 0), (self.epy_fft64_v18, 0))
        self.connect((self.epy_unpad48_v19, 0), (self.epy_polar_decode_v19, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "capstone_v22_packetized_pure_system")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_tx_bits(self):
        return self.tx_bits

    def set_tx_bits(self, tx_bits):
        self.tx_bits = tx_bits
        self.set_subcarrier_rate(int(self.payload_rate*self.tx_bits/self.payload_len))
        self.epy_bits_to_bpsk_v19.tx_bits = self.tx_bits
        self.epy_bpsk_hard_bits_v19.tx_bits = self.tx_bits
        self.epy_pad48_v19.tx_bits = self.tx_bits
        self.epy_unpad48_v19.tx_bits = self.tx_bits

    def get_payload_rate(self):
        return self.payload_rate

    def set_payload_rate(self, payload_rate):
        self.payload_rate = payload_rate
        self.set_subcarrier_rate(int(self.payload_rate*self.tx_bits/self.payload_len))

    def get_payload_len(self):
        return self.payload_len

    def set_payload_len(self, payload_len):
        self.payload_len = payload_len
        self.set_subcarrier_rate(int(self.payload_rate*self.tx_bits/self.payload_len))
        self.epy_crc8_append_v19.payload_len = self.payload_len
        self.epy_crc8_check_v19.payload_len = self.payload_len
        self.epy_payload_activity_orig_v19_9.n_bits = self.payload_len
        self.epy_payload_activity_rec_v19_9.n_bits = self.payload_len
        self.epy_polar_decode_v19.info_len = (self.payload_len+self.crc_len)
        self.epy_polar_encode_v19.info_len = (self.payload_len+self.crc_len)

    def get_subcarrier_rate(self):
        return self.subcarrier_rate

    def set_subcarrier_rate(self, subcarrier_rate):
        self.subcarrier_rate = subcarrier_rate
        self.set_samp_rate(self.subcarrier_rate)

    def get_waveform_rate(self):
        return self.waveform_rate

    def set_waveform_rate(self, waveform_rate):
        self.waveform_rate = waveform_rate
        self.qtgui_freq_sink_txrx.set_frequency_range(0, self.waveform_rate)
        self.qtgui_time_sink_waveform.set_samp_rate(self.waveform_rate)

    def get_taps(self):
        return self.taps

    def set_taps(self, taps):
        self.taps = taps
        self.channels_channel_model_0.set_taps(self.taps)

    def get_session_json(self):
        return self.session_json

    def set_session_json(self, session_json):
        self.session_json = session_json
        self.epy_oqs_v18_descrambler.session_json = self.session_json
        self.epy_oqs_v18_scrambler.session_json = self.session_json

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.blocks_throttle_payload_bytes.set_sample_rate(self.samp_rate)
        self.qtgui_time_sink_subcarriers.set_samp_rate(self.samp_rate)

    def get_polar_n(self):
        return self.polar_n

    def set_polar_n(self, polar_n):
        self.polar_n = polar_n
        self.epy_pad48_v19.polar_n = self.polar_n
        self.epy_polar_decode_v19.polar_n = self.polar_n
        self.epy_polar_encode_v19.polar_n = self.polar_n
        self.epy_unpad48_v19.polar_n = self.polar_n

    def get_output_payload_file(self):
        return self.output_payload_file

    def set_output_payload_file(self, output_payload_file):
        self.output_payload_file = output_payload_file
        self.blocks_file_sink_payload_rx.open(self.output_payload_file)

    def get_noise_voltage(self):
        return self.noise_voltage

    def set_noise_voltage(self, noise_voltage):
        self.noise_voltage = noise_voltage
        self.channels_channel_model_0.set_noise_voltage(self.noise_voltage)

    def get_noise_seed(self):
        return self.noise_seed

    def set_noise_seed(self, noise_seed):
        self.noise_seed = noise_seed

    def get_n_subcarriers(self):
        return self.n_subcarriers

    def set_n_subcarriers(self, n_subcarriers):
        self.n_subcarriers = n_subcarriers
        self.epy_oqs_v18_descrambler.n_subcarriers = self.n_subcarriers
        self.epy_oqs_v18_scrambler.n_subcarriers = self.n_subcarriers

    def get_input_payload_file(self):
        return self.input_payload_file

    def set_input_payload_file(self, input_payload_file):
        self.input_payload_file = input_payload_file
        self.blocks_file_source_payload.open(self.input_payload_file, False)

    def get_header_bits(self):
        return self.header_bits

    def set_header_bits(self, header_bits):
        self.header_bits = header_bits

    def get_frequency_offset(self):
        return self.frequency_offset

    def set_frequency_offset(self, frequency_offset):
        self.frequency_offset = frequency_offset

    def get_frame_sync_word(self):
        return self.frame_sync_word

    def set_frame_sync_word(self, frame_sync_word):
        self.frame_sync_word = frame_sync_word

    def get_fft_len(self):
        return self.fft_len

    def set_fft_len(self, fft_len):
        self.fft_len = fft_len
        self.epy_add_cp_v18.fft_len = self.fft_len
        self.epy_fft64_v18.fft_len = self.fft_len
        self.epy_ifft64_v18.fft_len = self.fft_len
        self.epy_ofdm_carrier_allocator_v18.fft_len = self.fft_len
        self.epy_ofdm_data_extractor_v18.fft_len = self.fft_len
        self.epy_remove_cp_v18.fft_len = self.fft_len

    def get_epsilon(self):
        return self.epsilon

    def set_epsilon(self, epsilon):
        self.epsilon = epsilon
        self.channels_channel_model_0.set_timing_offset(self.epsilon)

    def get_data_carriers(self):
        return self.data_carriers

    def set_data_carriers(self, data_carriers):
        self.data_carriers = data_carriers
        self.epy_ofdm_carrier_allocator_v18.data_carriers = self.data_carriers
        self.epy_ofdm_data_extractor_v18.data_carriers = self.data_carriers

    def get_crc_len(self):
        return self.crc_len

    def set_crc_len(self, crc_len):
        self.crc_len = crc_len
        self.epy_crc8_append_v19.crc_len = self.crc_len
        self.epy_crc8_check_v19.crc_len = self.crc_len
        self.epy_polar_decode_v19.info_len = (self.payload_len+self.crc_len)
        self.epy_polar_encode_v19.info_len = (self.payload_len+self.crc_len)

    def get_cp_len(self):
        return self.cp_len

    def set_cp_len(self, cp_len):
        self.cp_len = cp_len
        self.epy_add_cp_v18.cp_len = self.cp_len
        self.epy_remove_cp_v18.cp_len = self.cp_len




def main(top_block_cls=capstone_v22_packetized_pure_system, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
