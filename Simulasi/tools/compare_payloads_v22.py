import sys, pathlib

def main(a,b):
    pa=pathlib.Path(a).read_bytes()
    pb=pathlib.Path(b).read_bytes()
    n=min(len(pa),len(pb))
    same = pa[:n]==pb[:n]
    print(f'tx_bytes={len(pa)}')
    print(f'rx_bytes={len(pb)}')
    print(f'compared_prefix_bytes={n}')
    print(f'prefix_match={same}')
    if not same:
        for i,(x,y) in enumerate(zip(pa[:n],pb[:n])):
            if x!=y:
                print(f'first_diff_index={i} tx={x} rx={y}')
                break

if __name__=='__main__':
    if len(sys.argv)!=3:
        print('usage: python3 compare_payloads_v21.py tx_file rx_file')
        raise SystemExit(1)
    main(sys.argv[1],sys.argv[2])
