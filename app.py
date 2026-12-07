#!/usr/bin/env python3
"""
Password Strength Checker
A small, responsive local web app. Password analysis happens entirely in
the browser; the password is never sent to this Python server.
Run: python app.py
Then open: http://127.0.0.1:8000
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8000

HTML = r"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101827">
<title>PassGuard — Password Strength Checker</title>
<style>
:root{--bg:#0c1422;--panel:#141f31;--panel2:#1b2940;--text:#edf3ff;--muted:#9eacc4;--line:#2b3a53;--mint:#5eead4;--blue:#7aa7ff;--pink:#f49ac2;--yellow:#f8d477;--red:#ff7777}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;min-height:100vh;background:radial-gradient(ellipse at 12% 8%,#20365a 0,transparent 34%),radial-gradient(ellipse at 92% 80%,#233b4c 0,transparent 30%),var(--bg);color:var(--text);font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{width:min(1120px,92%);margin:auto;padding:28px 0 42px}.top{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:34px}.brand{display:flex;align-items:center;gap:12px;font-weight:800;letter-spacing:.3px;font-size:19px}.logo{width:42px;height:42px;border-radius:14px;display:grid;place-items:center;background:linear-gradient(135deg,var(--mint),var(--blue));color:#102033;font-size:22px;box-shadow:0 8px 24px #5eead433}.tag{font-size:12px;color:var(--mint);border:1px solid #5eead455;padding:8px 12px;border-radius:99px;background:#5eead40d}
.hero{text-align:center;max-width:720px;margin:0 auto 30px}.eyebrow{color:var(--mint);font-size:12px;font-weight:800;letter-spacing:2px;text-transform:uppercase}.hero h1{font-size:clamp(32px,5vw,52px);line-height:1.08;margin:13px 0 12px;letter-spacing:-1.5px}.gradient{background:linear-gradient(90deg,#fff,var(--mint),var(--blue));-webkit-background-clip:text;background-clip:text;color:transparent}.hero p{color:var(--muted);font-size:16px;line-height:1.7;margin:0}
.layout{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(300px,.85fr);gap:20px;align-items:start}.card{background:linear-gradient(145deg,#18263aee,#111c2dee);border:1px solid #ffffff13;border-radius:24px;padding:25px;box-shadow:0 20px 60px #0003;backdrop-filter:blur(12px)}.card h2{font-size:18px;margin:0 0 7px}.sub{color:var(--muted);font-size:13px;line-height:1.6;margin:0 0 20px}
.field{display:flex;align-items:center;gap:8px;background:#0b1422;border:1px solid var(--line);border-radius:15px;padding:7px 8px 7px 15px;transition:.2s}.field:focus-within{border-color:var(--mint);box-shadow:0 0 0 3px #5eead41a}.field input{min-width:0;flex:1;background:none;border:0;outline:0;color:var(--text);font-size:16px;padding:11px 0}.field input::placeholder{color:#697991}.iconbtn{border:0;background:#24344c;color:#dce8fa;border-radius:10px;padding:10px 12px;cursor:pointer;font-size:13px}.iconbtn:hover{background:#304663}.hint{display:flex;justify-content:space-between;gap:10px;color:var(--muted);font-size:11px;margin:10px 2px 22px}
.meterhead{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}.meterhead span:first-child{font-size:13px;color:var(--muted)}#level{font-weight:800;font-size:13px;color:var(--yellow)}.track{height:10px;background:#26354b;border-radius:99px;overflow:hidden}.fill{height:100%;width:0;background:var(--red);border-radius:99px;transition:width .35s,background .35s}
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0 23px}.metric{background:#ffffff08;border:1px solid #ffffff0d;border-radius:14px;padding:13px}.metric strong{display:block;font-size:20px}.metric small{color:var(--muted);font-size:11px}
.checks{display:grid;grid-template-columns:1fr 1fr;gap:10px}.check{display:flex;gap:9px;align-items:center;color:var(--muted);font-size:12px;padding:10px 11px;background:#ffffff06;border-radius:11px}.dot{width:19px;height:19px;flex:0 0 19px;border-radius:50%;display:grid;place-items:center;background:#344158;color:#9eacc4;font-size:11px}.check.ok{color:#d9fdf5}.check.ok .dot{background:#1b655b;color:#8cf5df}
.tip{margin-top:18px;padding:14px 15px;border-radius:14px;background:#5eead40d;border:1px solid #5eead426;color:#c8d8e9;font-size:12px;line-height:1.6}.tip b{color:var(--mint)}
.sidecard{position:relative;overflow:hidden}.sidecard:after{content:"✦";position:absolute;right:20px;top:15px;color:#5eead433;font-size:68px}.sidecard h2{margin-bottom:8px}.advice{display:flex;gap:12px;margin:17px 0;align-items:flex-start}.advice .num{width:29px;height:29px;flex:0 0 29px;display:grid;place-items:center;border-radius:10px;background:#7aa7ff1c;color:var(--blue);font-weight:800;font-size:12px}.advice b{display:block;font-size:13px;margin:1px 0 4px}.advice p{margin:0;color:var(--muted);font-size:12px;line-height:1.55}
.privacy{display:flex;gap:12px;align-items:center;margin-top:20px;padding:15px;border:1px solid #5eead433;border-radius:15px;background:#5eead409}.privacy .shield{font-size:22px}.privacy b{display:block;color:var(--mint);font-size:12px;margin-bottom:3px}.privacy span{font-size:11px;color:var(--muted);line-height:1.5}
.footer{text-align:center;color:#7788a2;font-size:11px;margin-top:25px;line-height:1.7}
@media(max-width:760px){.wrap{width:min(620px,92%);padding-top:18px}.top{margin-bottom:27px}.layout{grid-template-columns:1fr}.card{padding:21px;border-radius:20px}.hero{margin-bottom:24px}.hero p{font-size:14px}.tag{font-size:10px}.sidecard:after{font-size:52px}}
@media(max-width:390px){.checks{grid-template-columns:1fr}.metrics{gap:7px}.metric{padding:10px}.metric strong{font-size:17px}.hint{font-size:10px}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="brand"><div class="logo">⌁</div>PassGuard</div>
    <div class="tag">● GRATIS · PRIVAT · INSTAN</div>
  </header>
  <section class="hero">
    <div class="eyebrow">Your digital safety starts here</div>
    <h1>Seberapa kuat <span class="gradient">kata sandimu?</span></h1>
    <p>Uji kekuatan password dalam hitungan detik. Dapatkan penilaian dan tips sederhana untuk membuat akunmu lebih aman.</p>
  </section>
  <main class="layout">
    <section class="card">
      <h2>Periksa password</h2>
      <p class="sub">Masukkan kata sandi untuk melihat hasil analisis secara langsung.</p>
      <div class="field">
        <input id="password" type="password" placeholder="Ketik password di sini..." autocomplete="new-password" spellcheck="false" aria-label="Masukkan password">
        <button class="iconbtn" id="toggle" type="button" aria-label="Tampilkan password">Lihat</button>
        <button class="iconbtn" id="clear" type="button" aria-label="Hapus password">✕</button>
      </div>
      <div class="hint"><span>Jangan gunakan password asli jika sedang berbagi layar.</span><span id="length">0 karakter</span></div>
      <div class="meterhead"><span>TINGKAT KEKUATAN</span><span id="level">Belum diuji</span></div>
      <div class="track"><div class="fill" id="fill"></div></div>
      <div class="metrics">
        <div class="metric"><strong id="score">—</strong><small>Skor / 100</small></div>
        <div class="metric"><strong id="crack">—</strong><small>Perkiraan kompleksitas</small></div>
        <div class="metric"><strong id="chars">0</strong><small>Jumlah karakter</small></div>
      </div>
      <div class="checks">
        <div class="check" id="c-length"><span class="dot">•</span>Minimal 12 karakter</div>
        <div class="check" id="c-upper"><span class="dot">•</span>Huruf besar (A–Z)</div>
        <div class="check" id="c-lower"><span class="dot">•</span>Huruf kecil (a–z)</div>
        <div class="check" id="c-number"><span class="dot">•</span>Angka (0–9)</div>
        <div class="check" id="c-symbol"><span class="dot">•</span>Simbol khusus</div>
        <div class="check" id="c-common"><span class="dot">•</span>Tidak mudah ditebak</div>
      </div>
      <div class="tip" id="tip"><b>Mulai dari sini:</b> Password yang kuat biasanya panjang, unik, dan tidak memakai informasi pribadi.</div>
    </section>
    <aside class="card sidecard">
      <h2>Tips membuat password kuat</h2>
      <p class="sub">Kebiasaan kecil yang membuat akun lebih terlindungi.</p>
      <div class="advice"><div class="num">01</div><div><b>Pilih frasa yang panjang</b><p>Gunakan 12–16 karakter atau lebih. Frasa acak lebih mudah diingat daripada kombinasi pendek yang rumit.</p></div></div>
      <div class="advice"><div class="num">02</div><div><b>Hindari data pribadi</b><p>Jangan gunakan nama, tanggal lahir, nomor telepon, atau kata umum seperti “password”.</p></div></div>
      <div class="advice"><div class="num">03</div><div><b>Gunakan password berbeda</b><p>Buat kata sandi unik untuk setiap akun dan pertimbangkan password manager.</p></div></div>
      <div class="advice"><div class="num">04</div><div><b>Aktifkan verifikasi dua langkah</b><p>Tambahkan lapisan keamanan ekstra melalui autentikasi dua faktor (2FA).</p></div></div>
      <div class="privacy"><div class="shield">🛡️</div><div><b>Password tetap di perangkatmu</b><span>Pengecekan dilakukan langsung di browser. Password tidak dikirim atau disimpan oleh aplikasi ini.</span></div></div>
    </aside>
  </main>
  <footer class="footer">PassGuard · Password Strength Checker<br>Alat edukasi sederhana — hasil skor bukan jaminan keamanan atau estimasi waktu pembobolan yang pasti.</footer>
</div>
<script>
const input=document.getElementById('password');
const common=['password','password123','123456','123456789','qwerty','qwerty123','admin','letmein','welcome','iloveyou','abc123','111111','000000','rahasia','sayang'];
const $=id=>document.getElementById(id);
function analyze(){
 const p=input.value, lower=p.toLowerCase(), unique=new Set(p).size;
 const tests={
  length:p.length>=12, upper:/[A-Z]/.test(p), lower:/[a-z]/.test(p),
  number:/[0-9]/.test(p), symbol:/[^A-Za-z0-9]/.test(p),
  common:p.length>0&&!common.some(w=>lower===w||lower.includes(w)&&p.length<16)
 };
 Object.entries(tests).forEach(([k,v])=>{const el=$('c-'+k);el.classList.toggle('ok',v);el.querySelector('.dot').textContent=v?'✓':'•'});
 $('length').textContent=p.length+' karakter';$('chars').textContent=p.length;
 if(!p){$('score').textContent='—';$('crack').textContent='—';$('level').textContent='Belum diuji';$('fill').style.width='0%';$('tip').innerHTML='<b>Mulai dari sini:</b> Password yang kuat biasanya panjang, unik, dan tidak memakai informasi pribadi.';return}
 let pool=0;if(/[a-z]/.test(p))pool+=26;if(/[A-Z]/.test(p))pool+=26;if(/[0-9]/.test(p))pool+=10;if(/[^A-Za-z0-9]/.test(p))pool+=32;
 let raw=pool? p.length*Math.log2(pool):0;
 let score=Math.min(100,Math.round(raw*1.35));
 if(p.length<8)score=Math.min(score,35);
 if(common.some(w=>lower===w))score=Math.min(score,10);
 if(unique<=2&&p.length>5)score=Math.min(score,25);
 if(!tests.common)score=Math.min(score,25);
 const level=score<25?'Sangat lemah':score<45?'Lemah':score<65?'Cukup':score<85?'Kuat':'Sangat kuat';
 const color=score<25?'#ff7777':score<45?'#f49ac2':score<65?'#f8d477':score<85?'#7aa7ff':'#5eead4';
 $('score').textContent=score;$('level').textContent=level;$('level').style.color=color;
 $('fill').style.width=score+'%';$('fill').style.background=color;
 $('crack').textContent=raw<30?'Rendah':raw<55?'Sedang':raw<80?'Tinggi':'Sangat tinggi';
 let advice='Password sudah punya fondasi yang baik. Pastikan password ini unik untuk satu akun saja.';
 if(!tests.common&&p.length)advice='Hindari kata atau pola yang umum. Buat kombinasi yang benar-benar unik.';
 else if(p.length<12)advice='Tambahkan panjang password. Usahakan minimal 12–16 karakter.';
 else if(!tests.symbol||!tests.number||!tests.upper||!tests.lower)advice='Tambahkan variasi huruf besar, huruf kecil, angka, dan simbol agar lebih sulit ditebak.';
 else if(score>=85)advice='Bagus! Tetap gunakan password unik dan aktifkan verifikasi dua langkah.';
 $('tip').innerHTML='<b>Saran:</b> '+advice;
}
input.addEventListener('input',analyze);
$('toggle').addEventListener('click',()=>{const show=input.type==='password';input.type=show?'text':'password';$('toggle').textContent=show?'Sembunyi':'Lihat';$('toggle').setAttribute('aria-label',show?'Sembunyikan password':'Tampilkan password')});
$('clear').addEventListener('click',()=>{input.value='';analyze();input.focus()});
</script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Halaman tidak ditemukan")
            return
        body = HTML.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Keep terminal output minimal; never log submitted form data.
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"PassGuard berjalan di http://{HOST}:{PORT}")
    print("Tekan Ctrl+C untuk menghentikan server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nServer dihentikan.")
        server.server_close()
