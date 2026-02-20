import threading
import time

def download(file_name, seconds):
    print(f"Start downloading {file_name}")
    time.sleep(seconds)
    print(f"Finished downloading {file_name}")

t1 = threading.Thread(target=download, args=("file1", 3))
t2 = threading.Thread(target=download, args=("file2", 2))

t1.start()
t2.start()

t1.join()
t2.join()

print("All downloads complete")