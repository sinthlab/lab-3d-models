"""Writes mockup/mockup.html: an orbitable three.js view of the mount, container, lid (opens with a button) and a full
stack of masks on a wall. Needs mockup/{container,mount,lid,masks}.stl (binary, as used) and mockup/outer.echo,
all made by build.sh. Three.js loads from unpkg."""
import base64, json, pathlib, re, struct

here = pathlib.Path(__file__).parent
log = (here / "outer.echo").read_text()
mock = json.loads(re.search(r"MOCK=(\{.*?\})", log).group(1))
cw, cd, ch = re.search(r"Container W x D x H = ([\d.]+) x ([\d.]+) x ([\d.]+)", log).groups()
depth = re.search(r"out from the wall ([\d.]+)", log).group(1)
mw, mh = re.search(r"Mount W x H = ([\d.]+) x ([\d.]+)", log).groups()


def b64(name):
    return base64.b64encode((here / name).read_bytes()).decode()


def grams(name, rho=1.27):
    raw = (here / name).read_bytes()
    vol = 0.0
    for i in range(struct.unpack("<I", raw[80:84])[0]):
        f = struct.unpack("<12f", raw[84 + 50 * i: 84 + 50 * i + 48])
        a, b, c = f[3:6], f[6:9], f[9:12]
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6
    return abs(vol) / 1000 * rho


mass = round(sum(grams(f"{p}.stl") for p in ["container", "mount", "lid"]) / 5) * 5

html = """<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
  #wrap{position:relative;height:560px;border-radius:var(--radius);overflow:hidden;border:1px solid var(--border)}
  #v{width:100%;height:560px;display:block;cursor:grab}
  .hint{position:absolute;left:12px;bottom:10px;font:12px var(--font-sans);color:var(--muted-foreground)}
  #lidbtn{position:absolute;right:12px;top:12px;font:13px var(--font-sans);padding:6px 12px;border-radius:var(--radius);
    border:1px solid var(--border);background:var(--card);color:var(--card-foreground);cursor:pointer}
  #err{display:none;padding:16px;font:13px var(--font-sans);color:var(--muted-foreground)}
  .facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin-top:10px;font:13px var(--font-sans)}
  .facts div{padding:8px 10px;border:1px solid var(--border);border-radius:var(--radius)}
  .facts b{display:block;font-size:15px;color:var(--foreground)} .facts span{color:var(--muted-foreground)}
</style>
<script type="importmap">{"imports":{"three":"https://unpkg.com/three@0.160.0/build/three.module.js","three/addons/":"https://unpkg.com/three@0.160.0/examples/jsm/"}}</script>
</head><body>
<div id="wrap"><canvas id="v"></canvas><button id="lidbtn">Open lid</button><div id="err">3D view needs WebGL and internet (three.js from unpkg).</div>
<div class="hint">drag to orbit · scroll to zoom</div></div>
<div class="facts">
  <div><b>@@SIZE@@</b><span>container W × D × H; @@DEPTH@@ mm off the wall with the lid</span></div>
  <div><b>50 masks</b><span>lying flat; pull the bottom one out the slot</span></div>
  <div><b>3 parts, ~@@MASS@@ g PETG</b><span>mount, container, lid; no supports</span></div>
  <div><b>Hinge pin</b><span>2 pieces of 1.75 mm filament</span></div>
</div>
<script type="module">
import * as THREE from "three";
import {STLLoader} from "three/addons/loaders/STLLoader.js";
import {OrbitControls} from "three/addons/controls/OrbitControls.js";
const M=@@MOCK@@, canvas=document.getElementById("v"), btn=document.getElementById("lidbtn");
try{
  const r=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true});
  r.setPixelRatio(devicePixelRatio);
  const scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(35,1,1,6000);
  scene.add(new THREE.HemisphereLight(0xffffff,0x8899aa,1.5));
  const sun=new THREE.DirectionalLight(0xffffff,1.7);sun.position.set(-300,500,-600);scene.add(sun);
  const L=new STLLoader();
  const geo=s=>{const g=L.parse(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer);g.computeVertexNormals();return g;};
  const mat=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.55},o));
  const g=new THREE.Group();g.rotation.x=-Math.PI/2;scene.add(g);  // OpenSCAD Z-up, Y out of the wall -> three Y-up, -Z out of the wall
  g.add(new THREE.Mesh(geo("@@MOUNT@@"),mat(0xa7afb8)));
  g.add(new THREE.Mesh(geo("@@CONTAINER@@"),mat(0x3f7cac)));
  g.add(new THREE.Mesh(geo("@@MASKS@@"),mat(0xf4f4f0,{roughness:.9})));
  const pivot=new THREE.Group();pivot.position.set(0,M.ya,M.za);g.add(pivot);
  const lid=new THREE.Mesh(geo("@@LID@@"),mat(0x6a9cc4));lid.position.set(0,-M.ya,-M.za);pivot.add(lid);
  const wall=new THREE.Mesh(new THREE.PlaneGeometry(3000,2000),new THREE.MeshStandardMaterial({color:0xe9e6df,roughness:1}));
  const H=M.mz1-M.mz0;wall.position.set(M.out_w/2,H/2,M.mount_t+1.6);wall.rotation.y=Math.PI;scene.add(wall);
  cam.position.set(M.out_w/2-430,H*0.95,-650);
  const ctl=new OrbitControls(cam,canvas);ctl.target.set(M.out_w/2,H*0.42,-55);ctl.enableDamping=true;
  ctl.minAzimuthAngle=Math.PI/2+0.05;ctl.maxAzimuthAngle=-Math.PI/2-0.05;ctl.maxDistance=1800;ctl.minDistance=250;ctl.update();
  let target=0, ang=0;
  btn.onclick=()=>{target=target?0:95;btn.textContent=target?"Close lid":"Open lid";};
  const size=()=>{const w=canvas.clientWidth;r.setSize(w,560,false);cam.aspect=w/560;cam.updateProjectionMatrix();};
  addEventListener("resize",size);size();
  (function loop(){ang+=(target-ang)*0.12;pivot.rotation.x=ang*Math.PI/180;ctl.update();r.render(scene,cam);requestAnimationFrame(loop);})();
}catch(e){canvas.style.display="none";btn.style.display="none";document.getElementById("err").style.display="block";console.log(e);}
</script></body></html>"""

vals = {"MOCK": json.dumps(mock), "SIZE": f"{float(cw):.0f} × {float(cd):.0f} × {float(ch):.0f} mm",
        "DEPTH": f"{float(depth):.0f}", "MASS": str(mass),
        "MOUNT": b64("mount.stl"), "CONTAINER": b64("container.stl"), "LID": b64("lid.stl"), "MASKS": b64("masks.stl")}
html = re.sub(r"@@(\w+)@@", lambda m: vals[m.group(1)], html)   # one pass: never rescans the inserted base64
(here / "mockup.html").write_text(html)
print("wrote", here / "mockup.html", len(html) // 1024, "KiB;", mass, "g of PETG in 3 parts")
