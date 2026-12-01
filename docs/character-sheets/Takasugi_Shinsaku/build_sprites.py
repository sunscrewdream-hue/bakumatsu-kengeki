from PIL import Image
from pathlib import Path
import json
root=Path.cwd(); base=root/'docs/character-sheets/Takasugi_Shinsaku'; atl=base/'source_atlases'; out=root/'assets/takasugi'; out.mkdir(parents=True,exist_ok=True)
images={
'movement':(atl/'movement.png',2,3,['mid_guard','walk1','walk2','run1','run2','guard_low']),
'attack':(atl/'attack.png',3,3,['__unused__','high_windup','high_attack','__unused__','mid_thrust','low_slash','jumpcut','pistol','hit']),
'guard_recovery':(atl/'guard_recovery.png',3,3,['guard_high_walk1','guard_high_walk2','guard_high','guard_mid_walk1','guard_mid_walk2','down','guard_low_walk1','guard_low_walk2','getup']),
'clash_extra':(atl/'clash_extra.png',2,2,['clash_vertical','clash_push','launch','struggle']),
}
manifest=[]
corrected_keys={'mid_guard','walk1','walk2','run1','run2','mid_thrust','jumpcut','pistol','hit','launch'}
for label,(path,cols,rows,names) in images.items():
 im=Image.open(path).convert('RGBA'); w,h=im.size
 for i,name in enumerate(names):
  if name.startswith('__'): continue
  col,row=i%cols,i//cols
  x0=round(col*w/cols); x1=round((col+1)*w/cols); y0=round(row*h/rows); y1=round((row+1)*h/rows)
  override=base/'corrected_frames_v2'/f'{name}.png'; packaged_override=base/f'{name}.png' if name in corrected_keys else base/'__missing__'
  if override.exists():
   cell=Image.open(override).convert('RGBA')
  elif packaged_override.exists():
   cell=Image.open(packaged_override).convert('RGBA')
  else:
   cell=im.crop((x0+2,y0+2,x1-2,y1-2))
  alpha=cell.getchannel('A').point(lambda a:255 if a>=12 else 0); box=alpha.getbbox()
  if not box: raise RuntimeError(f'No alpha content: {label} {name}')
  pad=6; l=max(0,box[0]-pad); t=max(0,box[1]-pad); r=min(cell.width,box[2]+pad); b=min(cell.height,box[3]+pad)
  frame=cell.crop((l,t,r,b)); ow,oh=frame.size; scale=min(504/oh,640/ow)
  frame=frame.convert('RGBa').resize((max(1,round(ow*scale)),max(1,round(oh*scale))),Image.Resampling.LANCZOS).convert('RGBA')
  a=frame.getchannel('A').point(lambda v:0 if v<12 else (min(255,round(v*1.08)) if v<100 else 255))
  # Discard tiny disconnected cell-edge fragments while retaining the body and blade.
  small=a.resize((max(1,a.width//4),max(1,a.height//4)),Image.Resampling.BOX)
  sw,sh=small.size; mask=[[small.getpixel((xx,yy))>=48 for xx in range(sw)] for yy in range(sh)]; seen=set(); comps=[]
  for yy in range(sh):
   for xx in range(sw):
    if mask[yy][xx] and (xx,yy) not in seen:
     stack=[(xx,yy)]; seen.add((xx,yy)); comp=[]
     while stack:
      qx,qy=stack.pop(); comp.append((qx,qy))
      for nx,ny in ((qx-1,qy),(qx+1,qy),(qx,qy-1),(qx,qy+1)):
       if 0<=nx<sw and 0<=ny<sh and mask[ny][nx] and (nx,ny) not in seen: seen.add((nx,ny)); stack.append((nx,ny))
     comps.append(comp)
  if comps:
   biggest=max(len(c) for c in comps); keep={(x,y) for c in comps if len(c)>=max(3,biggest*.008) for x,y in c}
   keepmask=Image.new('L',(sw,sh),0)
   for xx,yy in keep: keepmask.putpixel((xx,yy),255)
   keepmask=keepmask.resize(a.size,Image.Resampling.NEAREST); from PIL import ImageChops; a=ImageChops.darker(a,keepmask)
  frame.putalpha(a)
  frame.save(base/f'{name}.png',optimize=True); runtime=out/f'{name}.webp'; frame.save(runtime,'WEBP',quality=89,method=5)
  manifest.append({'key':name,'source':f'corrected_frames_v2/{name}.png' if override.exists() else f'source_atlases/{label}.png','cell':'corrected override' if override.exists() else [col+1,row+1],'trimmed_source_px':[ow,oh],'runtime_px':[frame.width,frame.height],'bytes':runtime.stat().st_size})
# Use an individually generated clean mid-thrust pose instead of the affected atlas cell.
solo_path=base/'corrected_frames_v2'/'mid_thrust.png'; packaged_solo=base/'mid_thrust.png'
solo_source=solo_path if solo_path.exists() else packaged_solo if packaged_solo.exists() else atl/'mid_thrust_replacement.png'
solo=Image.open(solo_source).convert('RGBA'); a0=solo.getchannel('A').point(lambda a:255 if a>=12 else 0); box=a0.getbbox()
if not box: raise RuntimeError('mid-thrust replacement is empty')
l=max(0,box[0]-6);t=max(0,box[1]-6);r=min(solo.width,box[2]+6);b=min(solo.height,box[3]+6);solo=solo.crop((l,t,r,b)); sc=min(504/solo.height,640/solo.width);solo=solo.convert('RGBa').resize((round(solo.width*sc),round(solo.height*sc)),Image.Resampling.LANCZOS).convert('RGBA')
a=solo.getchannel('A').point(lambda v:0 if v<12 else (min(255,round(v*1.08)) if v<100 else 255));solo.putalpha(a);solo.save(base/'mid_thrust.png',optimize=True);solo.save(out/'mid_thrust.webp','WEBP',quality=89,method=5)
manifest=[m for m in manifest if m.get('key')!='mid_thrust']
manifest.append({'key':'mid_thrust','source':'corrected_frames_v2/mid_thrust.png' if solo_path.exists() else 'assets/takasugi/source_overrides/mid_thrust.png' if packaged_solo.exists() else 'source_atlases/mid_thrust_replacement.png','cell':'corrected override' if solo_path.exists() else 'single pose','runtime_px':[solo.width,solo.height],'bytes':(out/'mid_thrust.webp').stat().st_size})
expected=['clash_push','clash_vertical','down','getup','guard_high','guard_high_walk1','guard_high_walk2','guard_low','guard_low_walk1','guard_low_walk2','guard_mid_walk1','guard_mid_walk2','high_attack','high_windup','hit','jumpcut','launch','low_slash','mid_guard','mid_thrust','pistol','run1','run2','struggle','walk1','walk2']
missing=[k for k in expected if not (out/f'{k}.webp').exists()]
if missing: raise RuntimeError(f'Missing frames: {missing}')
(out/'sprite_manifest_v1.json').write_text(json.dumps({'character':'高杉晋作','reference':'高杉晋作_キャラクターシート_正式採用版.png','visible_height_reference_px':504,'frames':manifest},ensure_ascii=False,indent=2),encoding='utf-8')
print('runtime frames',len(list(out.glob('*.webp'))),'total KB',round(sum(p.stat().st_size for p in out.glob('*.webp'))/1024,1))
for key in expected:
 im=Image.open(out/f'{key}.webp'); print(key, im.size)
p=Image.open(base/'source_inputs/portrait.png').convert('RGB'); side=min(p.size); x=(p.width-side)//2; y=(p.height-side)//2; p=p.crop((x,y,x+side,y+side)).resize((512,512),Image.Resampling.LANCZOS); p.save(root/'assets/portraits/takasugi.webp','WEBP',quality=90,method=5)
