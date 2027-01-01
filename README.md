# Operating Systems Quick Reference Handbook

Computer Science Fundamentals · Book 05 · Eng. Mohamed Farouk

Extract the whole archive. Run a single example with Python 3.13 or check the collection from the root directory.

```sh
python3.13 chapter_01/ch01_layers.py
python3.13 verify.py
```

On Windows, use py -3.13 instead of python3.13. Use the standard library with assertions enabled. The thread exercises create local workers. The remaining programs use teaching models and sample data. No elevated access is required.

[Expected output](outputs.md) · [Code license](LICENSE.md)

| Page | Topic | File |
|---:|---|---|
| 11 | Crossing a privilege boundary | [ch01_layers.py](chapter_01/ch01_layers.py) |
| 14 | Buffering small writes | [ch01_batches.py](chapter_01/ch01_batches.py) |
| 17 | A cost model for system calls | [ch01_cost.py](chapter_01/ch01_cost.py) |
| 25 | Legal process transitions | [ch02_states.py](chapter_02/ch02_states.py) |
| 28 | Saving the next instruction | [ch02_context.py](chapter_02/ch02_context.py) |
| 31 | An I/O completion queue | [ch02_wake.py](chapter_02/ch02_wake.py) |
| 41 | First come, first served | [ch03_fcfs.py](chapter_03/ch03_fcfs.py) |
| 44 | Shortest job first | [ch03_sjf.py](chapter_03/ch03_sjf.py) |
| 47 | Round Robin and the quantum | [ch03_rr.py](chapter_03/ch03_rr.py) |
| 50 | Priority and aging | [ch03_aging.py](chapter_03/ch03_aging.py) |
| 59 | A reproducible lost update | [ch04_race.py](chapter_04/ch04_race.py) |
| 62 | Protecting a shared counter | [ch04_lock.py](chapter_04/ch04_lock.py) |
| 65 | Limited permits | [ch04_permits.py](chapter_04/ch04_permits.py) |
| 68 | A bounded work queue | [ch04_channel.py](chapter_04/ch04_channel.py) |
| 77 | A total order for locks | [ch05_order.py](chapter_05/ch05_order.py) |
| 80 | Following a wait cycle | [ch05_cycle.py](chapter_05/ch05_cycle.py) |
| 83 | Multiple resource instances | [ch05_instances.py](chapter_05/ch05_instances.py) |
| 91 | From bytes to frames | [ch06_translate.py](chapter_06/ch06_translate.py) |
| 94 | Mapping, presence and permission | [ch06_access.py](chapter_06/ch06_access.py) |
| 97 | Translation time | [ch06_tlb.py](chapter_06/ch06_tlb.py) |
| 107 | When more frames hurt | [ch07_fifo.py](chapter_07/ch07_fifo.py) |
| 110 | Recency changes the victim | [ch07_lru.py](chapter_07/ch07_lru.py) |
| 113 | A second chance | [ch07_clock.py](chapter_07/ch07_clock.py) |
| 116 | Measuring the working set | [ch07_window.py](chapter_07/ch07_window.py) |
| 125 | Travel in request order | [ch08_disk_fcfs.py](chapter_08/ch08_disk_fcfs.py) |
| 128 | The nearest pending track | [ch08_sstf.py](chapter_08/ch08_sstf.py) |
| 131 | SCAN to the boundary | [ch08_scan.py](chapter_08/ch08_scan.py) |
| 134 | LOOK turns at the last request | [ch08_look.py](chapter_08/ch08_look.py) |
| 141 | Reading Unix permissions | [ch09_permissions.py](chapter_09/ch09_permissions.py) |
| 144 | Two names for one inode | [ch09_names.py](chapter_09/ch09_names.py) |
| 147 | After the last unlink | [ch09_open.py](chapter_09/ch09_open.py) |
| 157 | Reading a load snapshot | [ch10_load.py](chapter_10/ch10_load.py) |
| 160 | Deltas between samples | [ch10_rates.py](chapter_10/ch10_rates.py) |
| 163 | Competing explanations | [ch10_triage.py](chapter_10/ch10_triage.py) |
