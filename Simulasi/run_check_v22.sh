#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 tools/check_session_v22.py kyber_ofdm_session_v22_oqs.json
