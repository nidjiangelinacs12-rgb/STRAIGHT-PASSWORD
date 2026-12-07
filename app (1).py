import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="PassGuard — Password Strength Checker",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

HTML = r"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--bg:#0c1422;--panel:#141f31;--text:#edf3ff;--muted:#9eacc4;--line:#2b3a53;--mint:#5eead4;--blue:#7aa7ff;--pink:#f49ac2;--yellow:#f8d477;--red:#ff7777}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 12% 8%,#20365a 0,transparent 34%),radial-gradient(ellipse at 92% 80%,#233b4c 0,transparent 30%),var(--bg);color:var(--text);font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;padding:22px}
.wrap{max-width:1050px;margin:auto}.top{display:flex;align-items:center;justify-content:space-between;margin-bottom:28px;gap:10px}.brand{display:flex;align-items:center;gap:11px;font-weight:800;font-size:19px}.logo{width:42px;height:42px;border-radius:14px;display:grid;place-items:center;background:linear-gradient(135deg,var(--mint),var(--blue));color:#102033;font-size:22px}.tag{font-size:11px;color:var(--mint);border:1px solid #5eead455;padding:8px 12px;border-radius:99px}
.hero{text-align:center;max-width:720px;margin:0 auto 27px}.eyebrow{color:var(--mint);font-size:11px;font-weight:800;letter-spacing:2px}.hero h1{font-size:clamp(30px,5vw,48px);line-height:1.1;margin:12px 0;letter-spacing:-1px}.gradient{background:linear-gradient(90deg,#fff,var(--mint),var(--blue));-webkit-background-clip:text;background-clip:text;color:transparent}.hero p{color:var(--muted);font-size:14px;line-height:1.7}
.layout{display:grid;grid-template-columns:1.15fr .85fr;gap:18px;align-items:start}.card{background:linear-gradient(145deg,#18263aee,#111c2dee);border:1px solid #ffffff16;border-radius:22px;padding:23px;box-shadow:0 18px 55px #0003}.card h2{font-size:18px;margin:0 0 7px}.sub{color:var(--muted);font-size:12px;line-height:1.6;margin:0 0 18px}
.field{display:flex;gap:8px;background:#0b1422;border:1px solid var(--line);border-radius:14px;padding:7px 8px 7px 14px}.field:focus-within{border-color:var(--mint);box-shadow:0 0 0 3px #5eead41a}.field input{min-width:0;flex:1;background:none;border:0;outline:0;color:var(--text);font-size:16px;padding:10px 0}.field input::placeholder{color:#697991}.btn{border:0;background:#24344c;color:#dce8fa;border-radius:10px;padding:9px 11px;cursor:pointer;font-size:12px}.hint{display:flex;justify-content:space-between;gap:8px;color:var(--muted);font-size:10px;margin:9px 2px 20px}.meterhead{display:flex;justify-content:space-between;margin-bottom:9px;font-size:12px}.meterhead span:first-child{color:var(--muted)}#level{font-weight:800}.track{height:9px;background:#26354b;border-radius:99px;overflow:hidden}.fill{height:100%;width:0;background:var(--red);border-radius:99px;transition:.3s}
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin:17px 0 21px}.metric{background:#ffffff08;border:1px solid #ffffff0d;border-radius:13px;padding:12px}.metric strong{display:block;font-size:20px}.metric small{color:var(--muted);font-size:10px}.checks{display:grid;grid-template-columns:1fr 1fr;gap:9px}.check{display:flex;gap:8px;align-items:center;color:var(--muted);font-size:11px;padding:10px;background:#ffffff06;border-radius:10px}.dot{width:18px;height:18px;flex:0 0 18px;border-radius:50%;display:grid;place-items:center;background:#344158;color:#9eacc4;font-size:11px}.check.ok{color:#d9fdf5}.check.ok .dot{background:#1b655b;color:#8cf5df}.tip{margin-top:16px;padding:13px 14px;border-radius:13px;background:#5eead40d;border:1px solid #5eead426;color:#c8d8e9;font-size:11px;line-height:1.6}.tip b{color:var(--mint)}
.advice{display:flex;gap:11px;margin:16px 0;align-items:flex-start}.num{width:28px;height:28px;flex:0 0 28px;display:grid;place-items:center;border-radius:9px;background:#7aa7ff1c;color:var(--blue);font-weight:800;font-size:11px}.advice b{display:block;font-size:12px;margin:1px 0 4px}.advice p{margin:0;color:var(--muted);font-size:11px;line-height:1.55}.privacy{display:flex;gap:11px;align-items:center;margin-top:19px;padding:13px;border:1px solid #5eead433;border-radius:14px;background:#5eead409}.privacy b{display:block;color:var(--mint);font-size:11px;margin-bottom:3px}.privacy span{font-size:10px;color:var(--muted);line-height:1.5}.foot{text-align:center;color:#7788a2;font-size:10px;margin:20px 0 3px;line-height:1.6}
@media(max-width:720px){body{padding:14px}.layout{grid-template-columns:1fr}.card{padding:19px}.hero{margin-bottom:21px}.tag{font-size:9px;padding:7px 9px}}
@media(max-width:380px){.checks{grid-template-columns:1fr}.metrics{gap:6px}.metric{padding:9px}.metric strong{font-size:17px}.hint{font-size:9px}}
</style>
</head>
<body><div class="wrap">
<header class="top"><div class="brand"><div class="logo">⌁</div>PassGuard</div><div class="tag">● GRATIS · PRIVAT · INSTAN</div></header>
<section class="hero"><div class="eyebrow">YOUR DIGITAL SAFETY STARTS HERE</div><h1>Seberapa kuat <span class="gradient">kata sandimu?</span></h1><p>Uji kekuatan password dalam hitungan detik. Dapatkan penilaian dan tips sederhana untuk membuat akunmu lebih aman.</p></section>
<main class="layout">
<section class="card"><h2>Periksa password</h2><p class="sub">Masukkan kata sandi untuk melihat hasil analisis secara langsung.</p>
<div class="field"><input id="pw" type="password" placeholder="Ketik password di sini..." autocomplete="off" spellcheck="false"><button class="btn" id="toggle">Lihat</button><button class="btn" id="clear">✕</button></div>
<div class="hint"><span>Gunakan contoh password saat presentasi.</span><span id="length">0 karakter</span></div>
<div class="meterhead"><span>TINGKAT KEKUATAN</span><span id="level">Belum diuji</span></div><div class="track"><div class="fill" id="fill"></div></div>
<div class="metrics"><div class="metric"><strong id="score">—</strong><small>Skor / 100</small></div><div class="metric"><strong id="complex">—</strong><small>Kompleksitas</small></div><div class="metric"><strong id="chars">0</strong><small>Jumlah karakter</small></div></div>
<div class="checks">
<div class="check" id="c-length"><span class="dot">•</span>Minimal 12 karakter</div><div class="check" id="c-upper"><span class="dot">•</span>Huruf besar (A–Z)</div>
<div class="check" id="c-lower"><span class="dot">•</span>Huruf kecil (a–z)</div><div class="check" id="c-number"><span class="dot">•</span>Angka (0–9)</div>
<div class="check" id="c-symbol"><span class="dot">•</span>Simbol khusus</div><div class="check" id="c-common"><span class="dot">•</span>Tidak mudah ditebak</div></div>
<div class="tip" id="tip"><b>Mulai dari sini:</b> Password yang kuat biasanya panjang, unik, dan tidak memakai informasi pribadi.</div>
</section>
<aside class="card"><h2>Tips membuat password kuat</h2><p class="sub">Kebiasaan kecil yang membuat akun lebih terlindungi.</p>
<div class="advice"><div class="num">01</div><div><b>Pilih frasa yang panjang</b><p>Gunakan 12–16 karakter atau lebih. Frasa acak lebih baik daripada kombinasi pendek.</p></div></div>
<div class="advice"><div class="num">02</div><div><b>Hindari data pribadi</b><p>Jangan gunakan nama, tanggal lahir, nomor telepon, atau kata umum.</p></div></div>
<div class="advice"><div class="num">03</div><div><b>Gunakan password berbeda</b><p>Buat kata sandi unik untuk setiap akun dan pertimbangkan password manager.</p></div></div>
<div class="advice"><div class="num">04</div><div><b>Aktifkan verifikasi dua langkah</b><p>Tambahkan lapisan keamanan melalui autentikasi dua faktor (2FA).</p></div></div>
<div class="privacy"><div style="font-size:22px">🛡️</div><div><b>Password tidak dikirim ke server aplikasi</b><span>Analisis dilakukan langsung di browser dalam komponen halaman ini. Hindari memakai password akun asli saat demo.</span></div></div>
</aside></main><footer class="foot">PassGuard · Password Strength Checker<br>Alat edukasi sederhana — hasil skor bukan jaminan keamanan.</footer></div>
<script>
const input=document.getElementById('pw'),$=id=>document.getElementById(id);
const common=['password','password123','123456','123456789','qwerty','qwerty123','admin','letmein','welcome','iloveyou','abc123','111111','000000','rahasia','sayang'];
function analyze(){const p=input.value,lower=p.toLowerCase(),unique=new Set(p).size;
const t={length:p.length>=12,upper:/[A-Z]/.test(p),lower:/[a-z]/.test(p),number:/[0-9]/.test(p),symbol:/[^A-Za-z0-9]/.test(p),common:p.length>0&&!common.some(w=>lower===w||(lower.includes(w)&&p.length<16))};
Object.entries(t).forEach(([k,v])=>{let e=$('c-'+k);e.classList.toggle('ok',v);e.querySelector('.dot').textContent=v?'✓':'•'});
$('length').textContent=p.length+' karakter';$('chars').textContent=p.length;
if(!p){$('score').textContent='—';$('complex').textContent='—';$('level').textContent='Belum diuji';$('fill').style.width='0';$('tip').innerHTML='<b>Mulai dari sini:</b> Password yang kuat biasanya panjang, unik, dan tidak memakai informasi pribadi.';return}
let pool=0;if(/[a-z]/.test(p))pool+=26;if(/[A-Z]/.test(p))pool+=26;if(/[0-9]/.test(p))pool+=10;if(/[^A-Za-z0-9]/.test(p))pool+=32;
let raw=pool?p.length*Math.log2(pool):0,score=Math.min(100,Math.round(raw*1.35));
if(p.length<8)score=Math.min(score,35);if(common.some(w=>lower===w))score=Math.min(score,10);if(unique<=2&&p.length>5)score=Math.min(score,25);if(!t.common)score=Math.min(score,25);
let level=score<25?'Sangat lemah':score<45?'Lemah':score<65?'Cukup':score<85?'Kuat':'Sangat kuat',color=score<25?'#ff7777':score<45?'#f49ac2':score<65?'#f8d477':score<85?'#7aa7ff':'#5eead4';
$('score').textContent=score;$('level').textContent=level;$('level').style.color=color;$('fill').style.width=score+'%';$('fill').style.background=color;$('complex').textContent=raw<30?'Rendah':raw<55?'Sedang':raw<80?'Tinggi':'Sangat tinggi';
let a='Password sudah punya fondasi yang baik. Pastikan password ini unik untuk satu akun saja.';if(!t.common)a='Hindari kata atau pola yang umum. Buat kombinasi yang benar-benar unik.';else if(p.length<12)a='Tambahkan panjang password. Usahakan minimal 12–16 karakter.';else if(!t.symbol||!t.number||!t.upper||!t.lower)a='Tambahkan variasi huruf besar, huruf kecil, angka, dan simbol.';else if(score>=85)a='Bagus! Tetap gunakan password unik dan aktifkan verifikasi dua langkah.';
$('tip').innerHTML='<b>Saran:</b> '+a;}
input.addEventListener('input',analyze);$('toggle').onclick=()=>{let show=input.type==='password';input.type=show?'text':'password';$('toggle').textContent=show?'Sembunyi':'Lihat'};$('clear').onclick=()=>{input.value='';analyze();input.focus()};
</script></body></html>"""

# The password checker runs inside the browser iframe.
# The entered password is not passed to Python or stored in Streamlit session state.
components.html(HTML, height=1030, scrolling=True)
