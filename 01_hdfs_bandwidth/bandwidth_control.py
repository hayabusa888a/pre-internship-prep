# ファイルコピー時に転送速度を制御する仕組みを作成する

import time
import shutil

# ファイルのコピー開始から終了までの時間を計測

def base_line_copy(src, dest_dir):
    # baseラインのコピーを作成する
    start = time.perf_counter() #計測開始
    shutil.copy(src, dest_dir) #コピー
    end = time.perf_counter() #計測終了
    exe_time = end-start
    return exe_time

def main():
    print(base_line_copy('current_data/dummy_100mb.txt', 'destination'))

if __name__ == '__main__':
    main()

