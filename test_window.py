from game import Game,Filename
from math import hypot,atan2,degrees
import time
def verify(ascend):
    g=Game()
    g.cursor=lambda:None
    g.taskMgr.remove('marche')
    e=g.event
    path=[(13.45,3.51),(12.25,3.51),'A',(9.92,3.51),(9.92,6.86),(9.54,6.86),'Salon',(9.54,8.91),'C',(13.54,8.91),(13.54,10),'Cour',(13.54,11.67)]
    times=[]
    wait=0
    def step(task):
        nonlocal wait
        times.append(time.perf_counter())
        if len(times)>2600:raise RuntimeError(path)
        if len(times)==1 and ascend:e.t=196
        if wait:wait-=1
        elif path and not e.lift:
            item=path[0]
            if isinstance(item,str):
                g.h={'A':90,'Salon':0,'C':-90,'Cour':0}[item]
                g.use()
                assert g.doors.targets[item]
                path.pop(0)
                wait=47
            else:
                x,y=item
                if hypot(g.x-x,g.y-y)<.03:path.pop(0)
                else:
                    g.h=degrees(atan2(g.x-x,y-g.y))
                    g.keys.add('z')
        g.p=-9
        g.advance(1/60)
        g.keys.clear()
        if (ascend and g.z>=38.99) or (not ascend and not path):
            print('PASS',g.x,g.y,g.z,len(times),g.win.gsg.driver_renderer,flush=True)
            g.win.saveScreenshot(Filename('Captures/'+('ApresVisite' if ascend else 'SortieHall')+'.png'))
            g.taskMgr.stop()
            return task.done
        return task.cont
    def run(task):
        for i in range(6):
            if step(task)==task.done:return task.done
        return task.cont
    g.taskMgr.add(run,'verification')
    g.run()
    g.destroy()
if __name__=='__main__':verify(True)
