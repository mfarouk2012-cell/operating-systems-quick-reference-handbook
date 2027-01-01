from pathlib import Path
import contextlib, io, runpy
root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")
def run(name, expected, checks):
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        env = runpy.run_path(str(root / name))
    assert log.getvalue().strip() == expected, name
    exec(checks, env)
    return env
e1 = run('chapter_01/ch01_layers.py',"['user', 'kernel', 'user'] ['user']","assert len(a) == 3\nassert len(b) == 1\nassert a[1] == 'kernel'\nassert a[-1] == b[0]")
e2 = run('chapter_01/ch01_batches.py','9 calls','assert calls(0,8) == 0\nassert calls(1024,128) == 8\nassert n == 9\nassert calls(7,20) == 1')
e3 = run('chapter_01/ch01_cost.py','512.1 0.6 microseconds','assert slow == 512.1\nassert fast == 0.6\nassert cost(0,1) == 0.0\nassert cost(1000,1000,1) == 1.1')
e4 = run('chapter_02/ch02_states.py','new ready True\nready run True\nrun wait True\nwait ready True',"assert valid('run','wait') == True\nassert valid('wait','run') == False\nassert valid('exit','ready') == False\nassert valid('run','exit') == True")
e5 = run('chapter_02/ch02_context.py','900 104 {7: 104, 8: 904}','assert first == 900\nassert second == 104\nassert saved[8] == 904\nassert active == 7')
e6 = run('chapter_02/ch02_wake.py',"['B'] ['B', 'A'] B","assert before == ['B']\nassert after == ['B','A']\nassert chosen == 'B'\nassert list(ready) == ['A']")
e7 = run('chapter_03/ch03_fcfs.py','[(0, 5), (5, 8), (8, 12)]','assert slots[0] == (0,5)\nassert slots[2] == (8,12)\nassert schedule([(4,1)]) == [(4,5)]\nassert schedule([]) == []')
e8 = run('chapter_03/ch03_sjf.py',"{'B': 0, 'C': 3, 'A': 7} 3.3333333333333335","assert wait['B'] == 0\nassert wait['C'] == 3\nassert wait['A'] == 7\nassert sum(wait.values()) == 10")
e9 = run('chapter_03/ch03_rr.py',"{'B': 9, 'C': 11, 'A': 12}","assert end['A'] == 12\nassert end['B'] == 9\nassert end['C'] == 11\nassert rr(jobs,6)['A'] == 5")
e10 = run('chapter_03/ch03_aging.py','0 2 new\n6 4 new\n9 5 old',"assert score(2,2) == 2\nassert score(2,3) == 3\nassert winner(8) == 'new'\nassert winner(9) == 'old'")
e11 = run('chapter_04/ch04_race.py','1 2',"assert race == 1\nassert safe == 2\nassert replay([]) == 0\nassert replay(['Ar','Aw']) == 1")
e12 = run('chapter_04/ch04_lock.py','4000','assert total == 4000\nassert len(pool) == 4\nassert lock.locked() == False\nassert pool[0].is_alive() == False')
e13 = run('chapter_04/ch04_permits.py','True True False True\nextra release refused','assert a == True\nassert b == True\nassert c == False\nassert d == True')
e14 = run('chapter_04/ch04_channel.py','[6, 2, 8]','assert seen == [6,2,8]\nassert q.empty() == True\nassert q.maxsize == 2\nassert worker.is_alive() == False')
e15 = run('chapter_05/ch05_order.py',"['A', 'B'] ['A', 'B']","assert order('B','B') == ['B']\nassert a == ['A','B']\nassert b == a\nassert order() == []")
e16 = run('chapter_05/ch05_cycle.py','True False',"assert cycle(loop,'A') == True\nassert cycle(line,'A') == False\nassert cycle({},'Z') == False\nassert cycle({'X':'X'},'X') == True")
e17 = run('chapter_05/ch05_instances.py',"['A', 'B'] []","assert stuck(0,jobs) == ['A','B']\nassert stuck(1,jobs) == []\nassert stuck(0,{}) == []\nassert len(jobs) == 2")
e18 = run('chapter_06/ch06_translate.py','9096','assert physical(5000) == 9096\nassert physical(4095) == 24575\nassert physical(4096) == 8192\nassert physical(0) == 20480')
e19 = run('chapter_06/ch06_access.py','denied fault',"assert access(0,'r') == 'ok'\nassert access(0,'w') == 'denied'\nassert access(1,'w') == 'fault'\nassert access(9,'r') == 'invalid'")
e20 = run('chapter_06/ch06_tlb.py','0.98 103.0 ns\n0.5 151.0 ns','assert average(0.98) == 103.0\nassert average(0.5) == 151.0\nassert average(1) == 101.0\nassert average(0) == 201.0')
e21 = run('chapter_07/ch07_fifo.py','9 10','assert fifo(r,3) == 9\nassert fifo(r,4) == 10\nassert fifo([1,1],1) == 1\nassert fifo([],2) == 0')
e22 = run('chapter_07/ch07_lru.py','10 8','assert lru(r,3) == 10\nassert lru(r,4) == 8\nassert lru([2,2],1) == 1\nassert lru(r,5) == 5')
e23 = run('chapter_07/ch07_clock.py','(4, [3, 4])','assert a[0] == 4\nassert a[1] == [3,4]\nassert clock([1,1],1)[0] == 1\nassert clock([],2)[0] == 0')
e24 = run('chapter_07/ch07_window.py','[1, 1, 2, 3, 3, 2, 1]','assert a[:3] == [1,1,2]\nassert max(a) == 3\nassert a[-1] == 1\nassert sizes([],2) == []')
e25 = run('chapter_08/ch08_disk_fcfs.py','468','assert travel(50,r) == 468\nassert travel(50,r[:4]) == 344\nassert travel(50,[]) == 0\nassert travel(50,[50]) == 0')
e26 = run('chapter_08/ch08_sstf.py','[43, 24, 16, 82, 140, 170] 188','assert path[:3] == [43,24,16]\nassert total == 188\nassert nearest(5,[4,6])[0][0] == 4\nassert len(r) == 6')
e27 = run('chapter_08/ch08_scan.py','220','assert scan(50,r) == 220\nassert scan(50,[16]) == 34\nassert scan(50,[60]) == 110\nassert scan(50,[]) == 0')
e28 = run('chapter_08/ch08_look.py','188','assert look(50,r) == 188\nassert look(50,[16]) == 34\nassert look(50,[60]) == 10\nassert look(50,[]) == 0')
e29 = run('chapter_09/ch09_permissions.py','rw-r----- rwxr-xr-x',"assert mode('640') == 'rw-r-----'\nassert mode('755') == 'rwxr-xr-x'\nassert mode('888') == 'invalid'\nassert mode('75') == 'invalid'")
e30 = run('chapter_09/ch09_names.py','2 1 None',"assert before == 2\nassert count(42) == 1\nassert entries['copy'] == 42\nassert entries.get(link) == None")
e31 = run('chapter_09/ch09_open.py','record {}',"assert saved == 'record'\nassert len(names) == 0\nassert len(handles) == 0\nassert len(blocks) == 0")
e32 = run('chapter_10/ch10_load.py','(6.5, 3.2, 1.1) 2 480','assert avg[0] == 6.5\nassert avg[2] == 1.1\nassert now == 2\nassert tasks == 480')
e33 = run('chapter_10/ch10_rates.py','2.0 pages/s 30.0 ops/s','assert swap == 2.0\nassert io == 30.0\nassert rate(8,1,2) == None\nassert rate(0,1,0) == None')
e34 = run('chapter_10/ch10_triage.py','trace waits compare both',"assert ask(6,20,0,3) == 'trace waits'\nassert ask(7,92,2,1) == 'compare both'\nassert ask(4,91,0,0) == 'check CPU'\nassert ask(2,1,None,0) == 'need data'")

def rejects(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError(fn.__name__)

rejects(e2['calls'], 1, 0)
rejects(e9['rr'], [('A', 1)], 0)
rejects(e20['average'], 1.1)
rejects(e21['fifo'], [1], 0)
rejects(e22['lru'], [1], 0)
rejects(e23['clock'], [1], 0)
rejects(e24['sizes'], [1], 0)
r = [98,183,37,122,14,124,65,67]
assert e25['travel'](50, r) == 643
assert e26['nearest'](50, r)[1] == 205
assert e27['scan'](50, r) == 233
print('34 programs, 136 printed assertions, 7 rejection cases and 3 route totals passed.')
