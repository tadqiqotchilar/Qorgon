"""ko'rik: look.py nom:jamoa:daraja[:burchak] ... -> out/look.png"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import units as u; from units import *
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; js=a[1:]; LINE[0]=.0045
reset(48,sun=3.7,amb=.95); n=len(js); W=float(os.environ.get("LW","1.05"))
s=bpy.context.scene; cols=min(n,5); rows=(n+cols-1)//cols; dv=Vector((C(math.radians(16))/math.sqrt(2),C(math.radians(16))/math.sqrt(2),S(math.radians(16)))); up=dv.cross(RIGHT).normalized()
import time
for k,j in enumerate(js):
    q=j.split(':'); t0=time.time(); R=Rig(); U[q[0]][0](R,q[1],int(q[2])); J=U[q[0]][1]('idle',0,1) if len(q)<5 else U[q[0]][1](q[4],int(q[5]),8); an=PI/4+(float(q[3]) if len(q)>3 else .35)
    stampR(R,J,T(*(RIGHT*((k%cols)-(cols-1)/2)*W-up*((k//cols)-(rows-1)/2)*1.25*float(os.environ.get("LH","1"))+dv*(k%3)*3))@RZ(an)); R.hide(); print('OK',j,round(time.time()-t0,1),flush=True)
s.render.resolution_x=int(cols*380*max(1,W/1.05*.95)); s.render.resolution_y=int(rows*475*max(1,W/1.05*.95)/W*float(os.environ.get("LH","1"))); cam=s.camera; cam.data.ortho_scale=max(cols*W,rows*1.25*float(os.environ.get("LH","1"))); cam.rotation_euler=(-dv).to_track_quat('-Z','Y').to_euler(); cam.location=up*.56+dv*30; s.render.film_transparent=False
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.62,.74,1,1); render(f'{OUT}/{out}.png'); print('OK',round(time.time()-t0,1))
