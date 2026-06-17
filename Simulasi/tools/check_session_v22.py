import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'kyber_ofdm_session_v22_oqs.json'
with open(path, 'r') as f:
    d = json.load(f)
print('kem_mode =', d.get('kem_mode'))
print('kem_name =', d.get('kem_name'))
print('n_subcarriers =', d.get('n_subcarriers'))
print('perm_len =', len(d.get('perm', [])))
print('inv_perm_len =', len(d.get('inv_perm', [])))
print('first_perm_8 =', d.get('first_perm_8'))
