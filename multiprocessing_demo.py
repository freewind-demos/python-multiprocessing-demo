# Python 多进程

import multiprocessing
import time

def worker(name):
    print(f"{name} 开始")
    time.sleep(1)
    print(f"{name} 完成")
    return name

if __name__ == "__main__":
    # 创建进程
    p1 = multiprocessing.Process(target=worker, args=("进程1",))
    p2 = multiprocessing.Process(target=worker, args=("进程2",))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("所有进程完成")

    # 进程池
    with multiprocessing.Pool(4) as pool:
        results = pool.map(worker, ["A", "B", "C", "D"])
