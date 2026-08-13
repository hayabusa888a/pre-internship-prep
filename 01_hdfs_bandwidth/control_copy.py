import os
import time

def rate_limited_copy(src, dest_dir, target_speed_mb_per_sec):
    dest_path = os.path.join(dest_dir, os.path.basename(src))
    target_time_per_chunk = 1 / target_speed_mb_per_sec
    print(target_time_per_chunk)
    with open(src, 'rb') as f_src, open(dest_path, 'wb' )  as f_dest:
        start_all = time.perf_counter() #全体の時間計測
        count = 0
        while True:
            start = time.perf_counter() #1回あたりの読み書き計測（start)
            chunk = f_src.read(1024 * 1024)
            if not chunk:
                end_all = time.perf_counter() #全体の時間計測
                break #中身が空っぽになったら終了
            f_dest.write(chunk)
            end = time.perf_counter() #1回あたりの読み書き計測（end)
            actual_time_per_chunk = end - start  
            count += 1
            print(count)
            if actual_time_per_chunk <= target_time_per_chunk:
                time.sleep(target_time_per_chunk - actual_time_per_chunk )
    return end_all - start_all


def main():
    print(rate_limited_copy('current_data/dummy_10mb.txt', 'destination', 2))

if __name__ == '__main__':
    main()

