import streamlit as st
import streamlit.components.v1 as components
import time, json

st.set_page_config(page_title="Coğrafya Simülasyonu", page_icon="🌍", layout="wide", initial_sidebar_state="expanded")

# ───── GLOBAL CSS ─────
st.markdown("""<style>
.main{background:#080e1a}
h1,h2,h3{font-family:'Segoe UI',sans-serif}
.stSidebar{background:#0c1222}
.block-container{padding-top:1.5rem}
section[data-testid="stSidebar"] .stRadio label{font-size:15px}
</style>""", unsafe_allow_html=True)

# ───── SIDEBAR NAV ─────
with st.sidebar:
    st.markdown("## 🌍 Coğrafya Simülasyonu")
    st.caption("Mekânın Sınırlarını Aşmak")
    st.markdown("---")
    sayfa = st.radio("Modül Seçin", [
        "📖 Kavramlar",
        "🏗️ Bina & Deprem",
        "🌱 Tarım & İklim",
        "⛷️ Erciyes & Enerji"
    ], label_visibility="collapsed")
    st.markdown("---")
    st.caption("9. Sınıf Coğrafya Projesi")

# ══════════════════════════════════════════════════════════════
#  SAYFA 1 — KAVRAMLAR
# ══════════════════════════════════════════════════════════════
if sayfa == "📖 Kavramlar":
    st.title("🌍 İnsan–Doğa Etkileşimi: Temel Kavramlar")

    INTRO_HTML = """
    <canvas id="cv" width="900" height="380" style="width:100%;border-radius:16px;background:#080e1a"></canvas>
    <script>
    const cv=document.getElementById('cv'),c=cv.getContext('2d');
    cv.width=cv.parentElement.clientWidth; cv.height=380;
    const W=cv.width, H=cv.height;
    let t=0;
    const stars=Array.from({length:120},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.5+.3,s:Math.random()*.02+.005,o:Math.random()}));
    const trees=Array.from({length:8},(_,i)=>({x:50+i*(W*.06),h:25+Math.random()*20}));
    const buildings=Array.from({length:6},(_,i)=>({x:W*.55+i*55,w:40+Math.random()*15,h:50+Math.random()*80}));

    function draw(){
      t+=.016; c.clearRect(0,0,W,H);

      // Sky gradient
      const g=c.createLinearGradient(0,0,0,H*.65);
      g.addColorStop(0,'#0a1628'); g.addColorStop(1,'#162a4a');
      c.fillStyle=g; c.fillRect(0,0,W,H*.65);

      // Stars
      stars.forEach(s=>{s.o+=s.s;if(s.o>1)s.s=-Math.abs(s.s);if(s.o<.1)s.s=Math.abs(s.s);
        c.beginPath();c.arc(s.x,s.y,s.r,0,6.28);c.fillStyle='rgba(255,255,255,'+s.o+')';c.fill();});

      // Moon
      c.beginPath();c.arc(W*.85,55,22,0,6.28);c.fillStyle='#e8e4d0';
      c.shadowBlur=30;c.shadowColor='rgba(230,225,200,.5)';c.fill();c.shadowBlur=0;

      // Mountains
      c.beginPath();c.moveTo(0,H*.55);
      c.bezierCurveTo(W*.12,H*.28,W*.22,H*.30,W*.3,H*.42);
      c.bezierCurveTo(W*.38,H*.52,W*.42,H*.25,W*.5,H*.15);
      c.bezierCurveTo(W*.58,H*.25,W*.62,H*.48,W*.7,H*.52);
      c.bezierCurveTo(W*.78,H*.56,W*.85,H*.38,W,H*.50);
      c.lineTo(W,H*.65);c.lineTo(0,H*.65);c.closePath();
      c.fillStyle='#1a3352';c.fill();

      // Snow caps
      c.beginPath();c.moveTo(W*.42,H*.25);c.lineTo(W*.5,H*.15);c.lineTo(W*.58,H*.25);
      c.lineTo(W*.54,H*.22);c.lineTo(W*.5,H*.18);c.lineTo(W*.46,H*.22);c.closePath();
      c.fillStyle='rgba(220,235,255,.7)';c.fill();

      // Ground
      const gg=c.createLinearGradient(0,H*.65,0,H);
      gg.addColorStop(0,'#1a4020');gg.addColorStop(1,'#0c2010');
      c.fillStyle=gg;c.fillRect(0,H*.65,W,H*.35);

      // LEFT: Nature (Determinism)
      // Trees
      trees.forEach(tr=>{
        const sw=Math.sin(t*1.5+tr.x*.02)*2.5;
        c.beginPath();c.moveTo(tr.x,H*.65);c.quadraticCurveTo(tr.x+sw,H*.65-tr.h/2,tr.x+sw*.8,H*.65-tr.h);
        c.strokeStyle='#3a6a28';c.lineWidth=3;c.stroke();
        c.beginPath();c.arc(tr.x+sw*.8,H*.65-tr.h-10,14,0,6.28);
        c.fillStyle='#2d8a2d';c.fill();
        c.beginPath();c.arc(tr.x+sw*.8-6,H*.65-tr.h-6,10,0,6.28);
        c.fillStyle='#3aaa3a';c.fill();
      });

      // Rain on nature side
      for(let i=0;i<20;i++){
        const rx=(i*37+t*80)%(.45*W), ry=((i*53+t*200)%(H*.35))+H*.3;
        c.beginPath();c.moveTo(rx,ry);c.lineTo(rx-1,ry+8);
        c.strokeStyle='rgba(100,180,255,.45)';c.lineWidth=1;c.stroke();
      }

      // RIGHT: City (Possibilism)
      buildings.forEach(b=>{
        // Building body
        c.fillStyle='#1c2a48';c.fillRect(b.x,H*.65-b.h,b.w,b.h);
        c.strokeStyle='#2a3a5a';c.lineWidth=1;c.strokeRect(b.x,H*.65-b.h,b.w,b.h);
        // Windows
        for(let r=0;r<Math.floor(b.h/18);r++){
          for(let wc=0;wc<2;wc++){
            const lit=Math.sin(t*2+r+wc+b.x)>.2;
            c.fillStyle=lit?'rgba(255,210,80,'+(0.5+Math.sin(t*3+r)*.2)+')':'rgba(10,15,30,.9)';
            c.fillRect(b.x+6+wc*(b.w/2-2),H*.65-b.h+8+r*18,b.w/2-10,10);
          }
        }
      });

      // Solar panels on roofs
      buildings.forEach((b,i)=>{
        if(i%2===0){
          c.fillStyle='#0a2040';c.fillRect(b.x+4,H*.65-b.h-6,b.w-8,5);
          const sh=.3+Math.sin(t*2+i)*.15;
          c.fillStyle='rgba(60,180,255,'+sh+')';c.fillRect(b.x+6,H*.65-b.h-5,8,3);
        }
      });

      // Wind turbine
      const tx=W*.72, ty=H*.35;
      c.beginPath();c.moveTo(tx,ty);c.lineTo(tx,H*.65);c.strokeStyle='#88a0b8';c.lineWidth=3;c.stroke();
      for(let bl=0;bl<3;bl++){
        const a=t*1.5+bl/3*6.28;
        c.beginPath();c.moveTo(tx,ty);c.lineTo(tx+Math.cos(a)*30,ty+Math.sin(a)*30);
        c.strokeStyle='#a0b8cc';c.lineWidth=3;c.lineCap='round';c.stroke();c.lineCap='butt';
      }
      c.beginPath();c.arc(tx,ty,4,0,6.28);c.fillStyle='#c0d0e0';c.fill();

      // Divider line
      c.setLineDash([8,6]);c.strokeStyle='rgba(255,255,255,.2)';c.lineWidth=2;
      c.beginPath();c.moveTo(W*.47,H*.1);c.lineTo(W*.47,H);c.stroke();c.setLineDash([]);

      // Labels
      c.font='bold 16px Segoe UI,sans-serif';c.textAlign='center';
      c.fillStyle='#ff6b6b';c.fillText('⛓️ Çevresel Determinizm',W*.23,H*.85);
      c.font='13px Segoe UI,sans-serif';c.fillStyle='rgba(255,255,255,.6)';
      c.fillText('"Doğa kader, insan çaresiz"',W*.23,H*.92);

      c.font='bold 16px Segoe UI,sans-serif';c.fillStyle='#00ff9d';
      c.fillText('🛠️ Possibilizm',W*.73,H*.85);
      c.font='13px Segoe UI,sans-serif';c.fillStyle='rgba(255,255,255,.6)';
      c.fillText('"Doğa bir olanak, insan uyum sağlar"',W*.73,H*.92);

      requestAnimationFrame(draw);
    }
    draw();
    </script>
    """
    components.html(INTRO_HTML, height=400)

    col1, col2 = st.columns(2)
    with col1:
        st.error("### ⛓️ Çevresel Determinizm")
        st.write("İnsanın yaşamını, kültürünü, ekonomisini tamamen **doğal çevre** belirler. İklim, yer şekilleri, toprak insanın kaderini yazar. Bu görüşe göre insanın yapabileceği pek bir şey yoktur.")
    with col2:
        st.success("### 🛠️ Possibilizm")
        st.write("Doğa sınırlar koyar ama insan **teknoloji, bilim ve mühendislik** ile bu sınırları aşabilir. Bu simülasyonda Possibilizm'in uygulamalarını test edeceksiniz.")

    st.info("👈 Sol menüden bir modül seçerek simülasyonlara başlayın!")

# ══════════════════════════════════════════════════════════════
#  SAYFA 2 — BİNA & DEPREM
# ══════════════════════════════════════════════════════════════
elif sayfa == "🏗️ Bina & Deprem":
    st.title("🏗️ Bina İnşaat & Deprem Simülatörü")
    st.write("Binanızı sıfırdan kurun, malzeme ve zemin seçin, sonra depremle test edin!")

    col_ctrl, col_vis = st.columns([1, 2])

    with col_ctrl:
        st.markdown("### 🔧 Yapı Ayarları")
        kat = st.slider("Kat Sayısı", 1, 15, 5)
        malzeme = st.selectbox("Taşıyıcı Malzeme", ["Çelik Konstrüksiyon", "Betonarme", "Tuğla Yığma", "Kerpiç"])
        zemin = st.selectbox("Zemin Türü", ["Sağlam Kaya", "Orta Sert Zemin", "Kum / Alüvyon"])
        temel = st.selectbox("Temel Sistemi", ["Sismik İzolatör", "Kazık Temel", "Standart Temel"])
        st.markdown("---")
        siddet = st.slider("Deprem Şiddeti", 3.0, 9.0, 6.5, 0.1)
        deprem_btn = st.button("🚨 DEPREMİ TETİKLE!", use_container_width=True)

    # Hasar hesaplama
    # Malzeme skoru (yüksek = daha dayanıklı)
    mal_skor = {"Çelik Konstrüksiyon": 95, "Betonarme": 70, "Tuğla Yığma": 35, "Kerpiç": 12}[malzeme]
    zem_skor = {"Sağlam Kaya": 90, "Orta Sert Zemin": 55, "Kum / Alüvyon": 20}[zemin]
    tem_skor = {"Sismik İzolatör": 95, "Kazık Temel": 60, "Standart Temel": 25}[temel]
    kat_penalty = max(0, (kat - 5) * 3)

    deprem_guc = (siddet - 3) / 6 * 100  # 3->0%, 9->100%
    dayaniklilik = (mal_skor * 0.4 + zem_skor * 0.25 + tem_skor * 0.35) - kat_penalty
    hasar = max(0, min(100, deprem_guc - dayaniklilik * 0.8 + (100 - dayaniklilik) * deprem_guc / 100))

    # Renk kodları
    mal_renk = {"Çelik Konstrüksiyon": "#4488cc", "Betonarme": "#888888", "Tuğla Yığma": "#bb6633", "Kerpiç": "#aa8844"}[malzeme]
    izo_on = 1 if temel == "Sismik İzolatör" else 0
    quake_on = 1 if deprem_btn else 0
    bina_sag = max(0, 100 - hasar) if deprem_btn else 100

    with col_vis:
        BINA_HTML = f"""
        <canvas id="bcv" width="700" height="520" style="width:100%;border-radius:16px;background:#080e1a"></canvas>
        <script>
        const cv=document.getElementById('bcv'),c=cv.getContext('2d');
        cv.width=cv.parentElement.clientWidth;cv.height=520;
        const W=cv.width,H=cv.height;
        let t=0;
        const QUAKE={quake_on},KAT={kat},ISO={izo_on};
        const HASAR={hasar:.1f},SAGLIK={bina_sag:.1f};
        const MAL_RENK='{mal_renk}';
        const ZEM='{zemin}';

        function draw(){{
          t+=.016;c.clearRect(0,0,W,H);

          // Sky
          const sg=c.createLinearGradient(0,0,0,H*.6);
          sg.addColorStop(0,'#0a1628');sg.addColorStop(1,'#162a4a');
          c.fillStyle=sg;c.fillRect(0,0,W,H*.6);

          // Stars
          for(let i=0;i<40;i++){{
            const sx=(i*83)%W,sy=(i*47)%(H*.4);
            const so=(Math.sin(t*1.8+i)+1)*.4;
            c.beginPath();c.arc(sx,sy,1,0,6.28);c.fillStyle='rgba(255,255,255,'+so+')';c.fill();
          }}

          // Ground
          const gBase=H*.72;
          let gCol1,gCol2;
          if(ZEM.includes('Kaya')){{gCol1='#3a4a3a';gCol2='#2a3a2a';}}
          else if(ZEM.includes('Orta')){{gCol1='#5a4a30';gCol2='#3a3020';}}
          else{{gCol1='#c8a860';gCol2='#a08040';}}
          const gg=c.createLinearGradient(0,gBase,0,H);
          gg.addColorStop(0,gCol1);gg.addColorStop(1,gCol2);
          c.fillStyle=gg;c.fillRect(0,gBase,W,H-gBase);

          // Ground label
          c.font='11px Segoe UI';c.fillStyle='rgba(255,255,255,.5)';c.textAlign='left';
          c.fillText('Zemin: '+ZEM,12,gBase+18);

          // Earthquake shake
          let shX=0,shY=0;
          if(QUAKE){{
            const intensity=HASAR/100;
            shX=Math.sin(t*25)*intensity*(ISO?2:10);
            shY=Math.cos(t*20)*intensity*(ISO?1.5:7);
          }}

          c.save();
          c.translate(shX,shY);

          // Building dimensions
          const bW=Math.min(160,W*.25);
          const flH=Math.min(32, 280/KAT);
          const bH=KAT*flH;
          const bX=W/2-bW/2;
          const bY=gBase-bH;

          // Isolator platform
          if(ISO){{
            const iW=bW+40,iX=bX-20,iY=gBase-12;
            // Springs
            for(let si=0;si<5;si++){{
              const sx=iX+iW*.15+si*(iW*.7/4);
              c.strokeStyle='#00d4ff';c.lineWidth=1.5;c.beginPath();
              for(let j=0;j<=6;j++){{
                const sy=iY+j*2,sxo=sx+(j%2===0?-4:4);
                j===0?c.moveTo(sxo,sy):c.lineTo(sxo,sy);
              }}c.stroke();
            }}
            // Platform
            c.fillStyle='#0a3050';c.fillRect(iX,iY+12,iW,5);
            c.shadowBlur=12;c.shadowColor='#00d4ff';
            c.fillStyle='rgba(0,212,255,.2)';c.fillRect(iX,iY+12,iW,5);c.shadowBlur=0;
            c.font='bold 9px Segoe UI';c.fillStyle='#00d4ff';c.textAlign='center';
            c.fillText('SİSMİK İZOLATÖR',W/2,gBase+12);
          }}

          // Draw each floor
          for(let f=0;f<KAT;f++){{
            const fy=bY+f*flH;
            const shade=f%2===0?0:15;
            // Floor body
            c.fillStyle=MAL_RENK;c.globalAlpha=.85+shade/200;
            c.fillRect(bX,fy,bW,flH);c.globalAlpha=1;
            // Floor border
            c.strokeStyle='rgba(0,0,0,.3)';c.lineWidth=1;c.strokeRect(bX,fy,bW,flH);
            // Windows
            const winCount=Math.max(2,Math.floor(bW/35));
            const winW=(bW-20)/winCount-6;
            for(let wi=0;wi<winCount;wi++){{
              const wx=bX+10+wi*(winW+6);
              const lit=!(QUAKE&&HASAR>50&&Math.sin(t*8+f+wi)>.3);
              c.fillStyle=lit?'rgba(255,220,80,'+(0.5+Math.sin(t*2.5+f*2)*.2)+')':'rgba(5,10,20,.9)';
              c.fillRect(wx,fy+Math.max(4,flH*.2),winW,flH-Math.max(8,flH*.4));
            }}
          }}

          // Roof
          c.fillStyle='rgba(0,0,0,.25)';c.fillRect(bX-4,bY-6,bW+8,6);

          // Cracks (quake damage)
          if(QUAKE&&HASAR>15){{
            const co=Math.min(HASAR/100,.95);
            c.strokeStyle='rgba(255,60,30,'+co+')';c.lineWidth=Math.min(HASAR/25,4);
            // Main crack
            c.beginPath();
            c.moveTo(bX+bW*.3,bY);
            c.lineTo(bX+bW*.5,bY+bH*.3);
            c.lineTo(bX+bW*.35,bY+bH*.6);
            c.lineTo(bX+bW*.55,bY+bH);c.stroke();
            if(HASAR>40){{
              c.beginPath();
              c.moveTo(bX+bW*.7,bY+bH*.1);
              c.lineTo(bX+bW*.55,bY+bH*.45);
              c.lineTo(bX+bW*.72,bY+bH*.8);c.stroke();
            }}
          }}

          // Collapse effect
          if(QUAKE&&HASAR>75){{
            // Falling debris
            for(let d=0;d<12;d++){{
              const dx=bX+Math.random()*bW;
              const dy=bY+Math.random()*bH;
              const ds=3+Math.random()*8;
              c.fillStyle='rgba('+Math.floor(Math.random()*100+100)+','+Math.floor(Math.random()*60+40)+',20,'+(Math.random()*.6)+')';
              c.fillRect(dx+Math.sin(t*3+d)*5,dy+Math.abs(Math.sin(t*2+d))*15,ds,ds);
            }}
            // Dust cloud
            for(let dc=0;dc<6;dc++){{
              const dcx=bX-20+Math.random()*(bW+40);
              const dcy=gBase-10-Math.random()*30;
              c.beginPath();c.arc(dcx,dcy,8+Math.random()*12,0,6.28);
              c.fillStyle='rgba(160,140,110,'+(0.15+Math.random()*.15)+')';c.fill();
            }}
          }}

          c.restore();

          // Seismograph at bottom-right
          const sgX=W*.68,sgY=H*.88,sgW=W*.28,sgH=40;
          c.fillStyle='rgba(0,0,0,.3)';c.fillRect(sgX,sgY-sgH/2,sgW,sgH);
          c.strokeStyle='rgba(255,255,255,.15)';c.strokeRect(sgX,sgY-sgH/2,sgW,sgH);
          // Baseline
          c.beginPath();c.moveTo(sgX,sgY);c.lineTo(sgX+sgW,sgY);
          c.strokeStyle='rgba(255,255,255,.1)';c.lineWidth=1;c.stroke();
          // Waveform
          c.beginPath();
          for(let i=0;i<sgW;i+=2){{
            const amp=QUAKE?(ISO?4:15)*Math.sin((i-t*200)*.08)*Math.exp(-Math.abs(i-sgW/2)/(sgW*.3)):0;
            i===0?c.moveTo(sgX+i,sgY+amp):c.lineTo(sgX+i,sgY+amp);
          }}
          c.strokeStyle=QUAKE?(HASAR>50?'#ff4757':'#ffd32a'):'#00ff9d';c.lineWidth=1.5;c.stroke();
          c.font='9px Segoe UI';c.fillStyle='rgba(255,255,255,.5)';c.textAlign='left';
          c.fillText('Sismograf',sgX+4,sgY-sgH/2+12);

          // Health bar
          const hbX=20,hbY=H-40,hbW=W*.3,hbH=18;
          c.fillStyle='rgba(0,0,0,.3)';c.fillRect(hbX,hbY,hbW,hbH);
          const hpFrac=SAGLIK/100;
          const hpCol=SAGLIK>70?'#00ff9d':(SAGLIK>35?'#ffd32a':'#ff4757');
          c.fillStyle=hpCol;c.fillRect(hbX,hbY,hbW*hpFrac,hbH);
          c.font='bold 12px Segoe UI';c.fillStyle='#fff';c.textAlign='center';
          c.fillText('Yapı Bütünlüğü: %'+Math.round(SAGLIK),hbX+hbW/2,hbY+13);

          // Material label
          c.font='11px Segoe UI';c.fillStyle='rgba(255,255,255,.4)';c.textAlign='center';
          c.fillText(KAT+' Kat • '+(QUAKE?'Deprem Aktif':'Deprem Bekleniyor'),W/2,24);

          requestAnimationFrame(draw);
        }}
        draw();
        </script>
        """
        components.html(BINA_HTML, height=540)

    if deprem_btn:
        st.markdown("---")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            renk = "🟢" if bina_sag > 70 else ("🟡" if bina_sag > 35 else "🔴")
            st.metric("Yapı Bütünlüğü", f"%{int(bina_sag)}", delta=f"-{int(hasar)}%")
        with c2:
            st.metric("Malzeme Skoru", f"{mal_skor}/100")
        with c3:
            st.metric("Zemin Skoru", f"{zem_skor}/100")
        with c4:
            st.metric("Temel Skoru", f"{tem_skor}/100")

        if bina_sag > 80:
            st.success(f"✅ **Mükemmel!** {siddet} şiddetindeki deprem binanıza zarar veremedi. **Possibilizm** kazandı — doğru malzeme, zemin ve teknoloji bağımlılığı kırdı!")
        elif bina_sag > 40:
            st.warning(f"⚠️ **Orta hasar.** Bina ayakta ama ciddi onarım lazım. Daha iyi malzeme veya sismik izolatör ekleyin.")
        else:
            st.error(f"💥 **Bina çöktü!** Determinizm kazandı — doğanın gücüne karşı hazırlıksız yakalandınız. Malzeme ve temel sisteminizi değiştirin!")

# ══════════════════════════════════════════════════════════════
#  SAYFA 3 — TARIM & İKLİM
# ══════════════════════════════════════════════════════════════
elif sayfa == "🌱 Tarım & İklim":
    st.title("🌱 Akıllı Tarım ve İklim Bağımlılığı Simülatörü")

    col_ctrl, col_vis = st.columns([1, 2])

    with col_ctrl:
        st.markdown("### 🚜 Çiftlik Ayarları")
        sistem = st.selectbox("Yetiştirme Sistemi", ["Açık Tarla", "Cam Sera", "Dikey Hidroponik Tesis"])
        sulama = st.selectbox("Sulama", ["Yağmura Bağımlı", "Motorlu Sulama", "Sensörlü Damla Sulama"])
        don_koruma = st.checkbox("❄️ Don Koruma Pervanesi Ekle")
        st.markdown("---")
        kriz = st.radio("İklim Krizi", ["☀️ Normal", "🏜️ Şiddetli Kuraklık", "❄️ İlkbahar Donu"])
        test_btn = st.button("🌾 Sezonu Başlat!", use_container_width=True)

    # Hesaplamalar
    is_hydro = "Hidroponik" in sistem
    is_sera = "Sera" in sistem
    is_drought = "Kuraklık" in kriz
    is_frost = "Don" in kriz
    is_damla = "Damla" in sulama
    is_rain_dep = "Yağmur" in sulama

    verim = 95
    if is_hydro:
        verim = 98 if not (is_drought or is_frost) else 93
    elif is_drought:
        if is_rain_dep: verim = 12
        elif is_damla: verim = 82
        else: verim = 45
    elif is_frost:
        if is_sera: verim = 88 if don_koruma else 55
        else: verim = 70 if don_koruma else 18

    drought_flag = 1 if is_drought and not is_hydro else 0
    frost_flag = 1 if is_frost and not is_hydro else 0
    hydro_flag = 1 if is_hydro else 0
    sera_flag = 1 if is_sera else 0

    with col_vis:
        FARM_HTML = f"""
        <canvas id="fcv" width="700" height="480" style="width:100%;border-radius:16px;background:#080e1a"></canvas>
        <script>
        const cv=document.getElementById('fcv'),c=cv.getContext('2d');
        cv.width=cv.parentElement.clientWidth;cv.height=480;
        const W=cv.width,H=cv.height;
        let t=0;
        const DROUGHT={drought_flag},FROST={frost_flag},HYDRO={hydro_flag},SERA={sera_flag};
        const VERIM={verim},DON_K={1 if don_koruma else 0};

        const plants=[];
        for(let i=0;i<9;i++)plants.push({{x:60+i*((W-120)/8),h:22+Math.random()*18,ph:Math.random()*6.28,fruit:Math.random()>.3}});

        const rain=[];
        for(let i=0;i<40;i++)rain.push({{x:Math.random()*W,y:Math.random()*H}});

        const snow=[];
        for(let i=0;i<35;i++)snow.push({{x:Math.random()*W,y:Math.random()*H,r:Math.random()*2+.5,s:Math.random()*.8+.3}});

        function draw(){{
          t+=.016;c.clearRect(0,0,W,H);

          if(HYDRO){{
            // Indoor facility
            c.fillStyle='#050d1a';c.fillRect(0,0,W,H);

            // Ceiling / structure
            c.fillStyle='#0a1525';c.fillRect(0,0,W,40);
            c.fillStyle='#0a1525';c.fillRect(0,0,8,H);
            c.fillStyle='#0a1525';c.fillRect(W-8,0,8,H);

            // LED strip
            const ledG=c.createLinearGradient(0,0,0,60);
            ledG.addColorStop(0,'rgba(180,60,255,.85)');ledG.addColorStop(1,'rgba(180,60,255,0)');
            c.fillStyle=ledG;c.fillRect(0,0,W,60);

            // LED dots
            for(let i=15;i<W;i+=28){{
              const br=.55+Math.sin(t*3+i*.08)*.35;
              c.beginPath();c.arc(i,14,4,0,6.28);
              c.fillStyle='rgba(200,100,255,'+br+')';
              c.shadowBlur=14;c.shadowColor='#c060ff';c.fill();c.shadowBlur=0;
            }}

            // Shelves
            c.strokeStyle='rgba(255,255,255,.04)';c.lineWidth=1;
            for(let y=80;y<H-80;y+=45){{c.beginPath();c.moveTo(20,y);c.lineTo(W-20,y);c.stroke();}}

            // Water tray
            const trayG=c.createLinearGradient(0,H-75,0,H);
            trayG.addColorStop(0,'#0a2818');trayG.addColorStop(1,'#061810');
            c.fillStyle=trayG;c.fillRect(12,H-75,W-24,65);

            // Water level
            c.fillStyle='rgba(30,120,200,.2)';c.fillRect(14,H-40,W-28,25);

            // Drip lines
            plants.forEach(p=>{{
              const dropY=55+((t*2)%1)*(H-140);
              c.beginPath();c.arc(p.x,dropY,2.5,0,6.28);
              c.fillStyle='rgba(50,180,255,'+(1-(t*2)%1)+')';c.fill();
            }});

            // Plants (lush)
            plants.forEach(p=>{{
              const sw=Math.sin(t*1.2+p.ph)*2;
              const gy=H-75,ph=p.h+35;
              c.beginPath();c.moveTo(p.x,gy);c.quadraticCurveTo(p.x+sw,gy-ph/2,p.x+sw*1.2,gy-ph);
              c.strokeStyle='#2e8a2e';c.lineWidth=3;c.stroke();
              for(let j=1;j<=3;j++){{
                const ly=gy-(ph/3)*j;
                c.beginPath();c.ellipse(p.x-12+sw*j*.2,ly,13,5,-.4,0,6.28);c.fillStyle='#3ab83a';c.fill();
                c.beginPath();c.ellipse(p.x+12+sw*j*.2,ly,13,5,.4,0,6.28);c.fillStyle='#2d9a2d';c.fill();
              }}
              if(p.fruit){{c.beginPath();c.arc(p.x+sw*1.2,gy-ph-8,8,0,6.28);c.fillStyle='#ff4433';c.fill();}}
            }});

            c.font='bold 13px Segoe UI';c.fillStyle='#00ff9d';c.textAlign='center';
            c.fillText('✓ HİDROPONİK TESİS — İklimden %100 bağımsız üretim, 7/24 hasat',W/2,H-8);

          }} else {{
            // OUTDOOR
            const skyG=c.createLinearGradient(0,0,0,H*.55);
            if(DROUGHT){{skyG.addColorStop(0,'#6a4510');skyG.addColorStop(1,'#b88030');}}
            else if(FROST){{skyG.addColorStop(0,'#1a2840');skyG.addColorStop(1,'#3a5878');}}
            else{{skyG.addColorStop(0,'#142848');skyG.addColorStop(1,'#2a5a85');}}
            c.fillStyle=skyG;c.fillRect(0,0,W,H*.55);

            // Sun (drought) or Moon (frost)
            if(DROUGHT){{
              c.beginPath();c.arc(W-60,50,28,0,6.28);c.fillStyle='rgba(255,200,40,.9)';
              c.shadowBlur=40;c.shadowColor='#ff8800';c.fill();c.shadowBlur=0;
              // Heat waves
              for(let i=0;i<5;i++){{
                const hx=W*.15+i*(W*.17);
                c.beginPath();c.moveTo(hx,30+Math.sin(t*2+i)*10);
                c.bezierCurveTo(hx+6,50,hx-6,70,hx,90+Math.sin(t*1.5+i)*8);
                c.strokeStyle='rgba(255,160,0,.1)';c.lineWidth=3;c.stroke();
              }}
            }} else if(FROST){{
              c.beginPath();c.arc(W-60,45,18,0,6.28);c.fillStyle='rgba(200,210,230,.8)';
              c.shadowBlur=25;c.shadowColor='rgba(180,200,230,.4)';c.fill();c.shadowBlur=0;
            }}

            // Sera glass
            if(SERA){{
              c.fillStyle='rgba(200,230,255,.08)';
              c.beginPath();c.moveTo(30,H*.52);c.lineTo(W/2,H*.2);c.lineTo(W-30,H*.52);c.closePath();c.fill();
              c.strokeStyle='rgba(200,230,255,.2)';c.lineWidth=1.5;
              c.beginPath();c.moveTo(30,H*.52);c.lineTo(W/2,H*.2);c.lineTo(W-30,H*.52);c.closePath();c.stroke();
              // Vertical frames
              for(let i=1;i<6;i++){{
                const frac=i/6;
                const fx=30+(W-60)*frac,fy=H*.52-(H*.32)*Math.abs(frac-.5)*2*(frac<.5?-1:1);
                c.beginPath();c.moveTo(fx,H*.52);c.lineTo(30+(W/2-30)*frac*2,H*.2+(H*.32)*(1-Math.abs(frac-.5)*2));
                c.strokeStyle='rgba(200,230,255,.1)';c.stroke();
              }}
            }}

            // Ground
            const gY=H*.55;
            const gG=c.createLinearGradient(0,gY,0,H);
            if(DROUGHT){{gG.addColorStop(0,'#6a4a18');gG.addColorStop(1,'#4a3210');}}
            else if(FROST){{gG.addColorStop(0,'#c8d8e8');gG.addColorStop(1,'#a0b8cc');}}
            else{{gG.addColorStop(0,'#3a5a20');gG.addColorStop(1,'#2a4010');}}
            c.fillStyle=gG;c.fillRect(0,gY,W,H-gY);

            // Cracks if drought
            if(DROUGHT){{
              c.strokeStyle='rgba(0,0,0,.3)';c.lineWidth=1.5;
              [[.08,.6,.2,.7,.12,.82],[.3,.58,.42,.68],[.5,.62,.65,.72,.55,.85],[.75,.6,.88,.7]].forEach(pts=>{{
                c.beginPath();for(let i=0;i<pts.length;i+=2)i===0?c.moveTo(pts[i]*W,pts[i+1]*H):c.lineTo(pts[i]*W,pts[i+1]*H);c.stroke();
              }});
            }}

            // Plants
            plants.forEach((p,idx)=>{{
              const gy=gY,ph=DROUGHT?p.h*.3:(FROST&&!DON_K?p.h*.45:p.h+22);
              const sw=DROUGHT?0:Math.sin(t*1.3+p.ph)*2;
              c.beginPath();c.moveTo(p.x,gy);
              if(DROUGHT)c.bezierCurveTo(p.x,gy-ph*.5,p.x+20,gy-ph*.8,p.x+24,gy-ph);
              else c.quadraticCurveTo(p.x+sw,gy-ph/2,p.x,gy-ph);
              c.strokeStyle=DROUGHT?'#7a5514':(FROST&&!DON_K?'#6688aa':'#3a7a28');c.lineWidth=2.5;c.stroke();

              if(!DROUGHT){{
                for(let j=1;j<=2;j++){{
                  const ly=gy-(ph/3)*j;
                  c.beginPath();c.ellipse(p.x-10+sw*j*.2,ly,11,5,-.4,0,6.28);
                  c.fillStyle=FROST?'#88a0b8':'#3ab83a';c.fill();
                  c.beginPath();c.ellipse(p.x+10+sw*j*.2,ly,11,5,.4,0,6.28);
                  c.fillStyle=FROST?'#7090a8':'#2d9a2d';c.fill();
                }}
                if(p.fruit&&!(FROST&&!DON_K)){{
                  c.beginPath();c.arc(p.x,gy-ph-6,6,0,6.28);
                  c.fillStyle=['#ff4433','#e8c21a','#55bb44'][idx%3];c.fill();
                }}
              }}
            }});

            // Rain (normal)
            if(!DROUGHT&&!FROST){{
              rain.forEach(r=>{{
                r.y+=4;r.x-=.8;if(r.y>H){{r.y=-10;r.x=Math.random()*W;}}if(r.x<0)r.x=W;
                c.beginPath();c.moveTo(r.x,r.y);c.lineTo(r.x-1.5,r.y+9);
                c.strokeStyle='rgba(100,180,255,.45)';c.lineWidth=1;c.stroke();
              }});
            }}

            // Snowflakes (frost)
            if(FROST){{
              snow.forEach(s=>{{
                s.y+=s.s;s.x+=(Math.random()-.5)*.4;if(s.y>H){{s.y=-5;s.x=Math.random()*W;}}
                c.beginPath();c.arc(s.x,s.y,s.r,0,6.28);c.fillStyle='rgba(210,225,245,.75)';c.fill();
              }});
            }}

            // Don koruma pervanesi
            if(DON_K&&FROST){{
              const px=W*.85,py=gY-30;
              c.beginPath();c.moveTo(px,py);c.lineTo(px,gY);c.strokeStyle='#556a78';c.lineWidth=3;c.stroke();
              for(let b=0;b<4;b++){{
                const ba=t*4+b/4*6.28;
                c.beginPath();c.moveTo(px,py);c.lineTo(px+Math.cos(ba)*22,py+Math.sin(ba)*22);
                c.strokeStyle='#88aabb';c.lineWidth=3;c.lineCap='round';c.stroke();c.lineCap='butt';
              }}
              c.beginPath();c.arc(px,py,4,0,6.28);c.fillStyle='#aac0d0';c.fill();
              // Warm air circles
              for(let w=0;w<3;w++){{
                const wr=15+w*12+(t*8)%15;
                c.beginPath();c.arc(px,py,wr,0,6.28);
                c.strokeStyle='rgba(255,120,40,'+(0.12-w*.03)+')';c.lineWidth=1;c.stroke();
              }}
              c.font='bold 9px Segoe UI';c.fillStyle='#ff8844';c.textAlign='center';
              c.fillText('DON KORUMA',px,gY+14);
            }}

            // Status text
            const statusTxt=DROUGHT?'⚠ KURAKLIK — Toprak çatladı, bitkiler kuruyor!':(FROST?(DON_K?'✓ DON KORUMA AKTİF — Pervaneler sıcak hava üfleyerek ürünleri koruyor':'⚠ DON — Bitkiler donuyor, ürün kaybı ciddi!'):'✓ Normal sezon — Yağışlar düzenli');
            const statusCol=DROUGHT?'rgba(255,80,40,.9)':(FROST?(DON_K?'rgba(255,136,68,.9)':'rgba(100,160,220,.9)'):'rgba(100,200,100,.8)');
            c.font='bold 12px Segoe UI';c.fillStyle=statusCol;c.textAlign='center';
            c.fillText(statusTxt,W/2,H-10);
          }}

          // Verim bar
          const vbX=12,vbY=12,vbW=160,vbH=22;
          c.fillStyle='rgba(0,0,0,.4)';c.fillRect(vbX,vbY,vbW,vbH);
          const vCol=VERIM>75?'#00ff9d':(VERIM>40?'#ffd32a':'#ff4757');
          c.fillStyle=vCol;c.fillRect(vbX,vbY,vbW*VERIM/100,vbH);
          c.font='bold 11px Segoe UI';c.fillStyle='#fff';c.textAlign='center';
          c.fillText('Verim: %'+{verim},vbX+vbW/2,vbY+15);

          requestAnimationFrame(draw);
        }}
        draw();
        </script>
        """
        components.html(FARM_HTML, height=500)

    if test_btn:
        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            st.metric("🌾 Hasat Verimi", f"%{verim}", delta=f"{verim-100}%")
        with c2:
            bag = 100 - verim
            st.metric("🔗 İklime Bağımlılık", f"%{bag}")
        if is_hydro:
            st.success("🏆 **Tam Bağımsızlık!** Hidroponik tesis dış iklimden izole. Kuraklık da don da etkisiz. Possibilizm'in zaferi!")
        elif verim > 75:
            st.info("✅ Sistem iyi çalışıyor ama hâlâ kısmen iklime bağlı. Tam bağımsızlık için Hidroponik sisteme geçin.")
        else:
            st.error("💀 **Kriz!** Ürünlerin büyük kısmı kayboldu. Doğa koşullarına aşırı bağımlısınız. Teknoloji yatırımı şart!")

# ══════════════════════════════════════════════════════════════
#  SAYFA 4 — ERCİYES & ENERJİ
# ══════════════════════════════════════════════════════════════
elif sayfa == "⛷️ Erciyes & Enerji":
    st.title("⛷️ Erciyes Dağı & Enerji Bağımsızlığı")

    tab1, tab2 = st.tabs(["🏔️ Erciyes Karlama", "⚡ Enerji Sistemi"])

    with tab1:
        st.markdown("### 🏔️ Erciyes Kayak Merkezi — Suni Kar Simülasyonu")
        col_c, col_v = st.columns([1, 2])
        with col_c:
            kar_yok = st.toggle("🌡️ Kar Yağmıyor (Küresel Isınma)", value=False)
            suni_kar = st.toggle("❄️ Suni Kar Makineleri Aktif", value=True)
            makine_say = st.slider("Karlama Ünitesi Sayısı", 5, 50, 25)

        turizm = 95 if not kar_yok else (88 if suni_kar else 8)
        snow_flag = 0 if (kar_yok and not suni_kar) else 1
        cannon_flag = 1 if suni_kar else 0

        with col_v:
            ERC_HTML = f"""
            <canvas id="ecv" width="700" height="400" style="width:100%;border-radius:16px;background:#080e1a"></canvas>
            <script>
            const cv=document.getElementById('ecv'),c=cv.getContext('2d');
            cv.width=cv.parentElement.clientWidth;cv.height=400;
            const W=cv.width,H=cv.height;let t=0;
            const SNOW={snow_flag},CANNON={cannon_flag},MCOUNT={makine_say};

            const flakes=[];for(let i=0;i<60;i++)flakes.push({{x:Math.random()*W,y:Math.random()*H,r:Math.random()*2+.5,s:Math.random()*1.2+.4,d:(Math.random()-.5)*.4}});

            function draw(){{
              t+=.016;c.clearRect(0,0,W,H);

              // Night sky
              const sg=c.createLinearGradient(0,0,0,H*.6);
              sg.addColorStop(0,'#080e22');sg.addColorStop(1,'#142848');
              c.fillStyle=sg;c.fillRect(0,0,W,H*.6);

              // Stars
              for(let i=0;i<30;i++){{
                c.beginPath();c.arc((i*71)%W,(i*43)%(H*.4),(Math.sin(t+i)+1)*.5+.3,0,6.28);
                c.fillStyle='rgba(255,255,255,'+(Math.sin(t*1.5+i)+1)*.35+')';c.fill();
              }}

              // Moon
              c.beginPath();c.arc(W*.88,35,15,0,6.28);c.fillStyle='rgba(230,225,200,.85)';
              c.shadowBlur=22;c.shadowColor='rgba(220,215,180,.4)';c.fill();c.shadowBlur=0;

              // Mountain
              c.beginPath();c.moveTo(0,H*.62);
              c.lineTo(W*.1,H*.52);c.lineTo(W*.25,H*.38);c.lineTo(W*.5,H*.08);
              c.lineTo(W*.75,H*.36);c.lineTo(W*.9,H*.5);c.lineTo(W,H*.58);
              c.lineTo(W,H);c.lineTo(0,H);c.closePath();
              c.fillStyle=SNOW?'#4a6888':'#405030';c.fill();

              // Snow cap
              if(SNOW){{
                c.beginPath();c.moveTo(W*.25,H*.38);c.lineTo(W*.5,H*.08);c.lineTo(W*.75,H*.36);
                c.lineTo(W*.65,H*.4);c.lineTo(W*.5,H*.18);c.lineTo(W*.35,H*.4);c.closePath();
                c.fillStyle='#d8e8f8';c.fill();
                c.beginPath();c.moveTo(W*.38,H*.32);c.lineTo(W*.5,H*.08);c.lineTo(W*.62,H*.32);
                c.lineTo(W*.56,H*.24);c.lineTo(W*.5,H*.16);c.lineTo(W*.44,H*.24);c.closePath();
                c.fillStyle='rgba(255,255,255,.55)';c.fill();
              }}

              // Ground
              const gG=c.createLinearGradient(0,H*.58,0,H);
              if(SNOW){{gG.addColorStop(0,'#b0c8e0');gG.addColorStop(1,'#8aa8c0');}}
              else{{gG.addColorStop(0,'#3a4828');gG.addColorStop(1,'#283818');}}
              c.fillStyle=gG;c.fillRect(0,H*.58,W,H*.42);

              // Ski lift
              const towers=[W*.15,W*.32,W*.5,W*.68];
              towers.forEach((tx,i)=>{{
                const ty=H*.42+i*8;
                c.beginPath();c.moveTo(tx,ty);c.lineTo(tx,H*.6);c.strokeStyle='#556677';c.lineWidth=2;c.stroke();
                c.beginPath();c.moveTo(tx-8,ty);c.lineTo(tx+8,ty);c.stroke();
              }});
              c.beginPath();towers.forEach((tx,i)=>i===0?c.moveTo(tx,H*.42):c.lineTo(tx,H*.42+i*8));
              c.strokeStyle='rgba(150,160,170,.6)';c.lineWidth=1.2;c.stroke();

              // Gondola
              const gp=((t*.2)%1);
              const gi=Math.floor(gp*3);
              const gf=gp*3-gi;
              const gx=towers[gi]*(1-gf)+towers[Math.min(gi+1,3)]*gf;
              const gy=(H*.42+gi*8)*(1-gf)+(H*.42+(gi+1)*8)*gf;
              c.fillStyle='#6688aa';c.fillRect(gx-6,gy+4,12,9);

              // Snow cannons
              if(CANNON){{
                const cCount=Math.min(MCOUNT/5,6);
                for(let ci=0;ci<cCount;ci++){{
                  const cx=W*.08+ci*(W*.15),cy=H*.57;
                  c.fillStyle='#2a3848';c.fillRect(cx,cy,14,10);
                  c.save();c.translate(cx+7,cy+4);c.rotate(-Math.PI*.38);
                  c.fillStyle='#3a4858';c.fillRect(-2,-12,5,16);c.restore();
                  // Spray
                  for(let sp=0;sp<5;sp++){{
                    const ag=((t*2.5+sp*.3+ci*.8)%1);
                    const spx=cx+7+Math.cos(-Math.PI*.38)*ag*45+(Math.random()-.5)*10;
                    const spy=cy+4+Math.sin(-Math.PI*.38)*ag*45+(Math.random()-.5)*10;
                    c.beginPath();c.arc(spx,spy,2,0,6.28);
                    c.fillStyle='rgba(210,235,255,'+(1-ag)+')';c.fill();
                  }}
                }}
              }}

              // Skier
              if(SNOW){{
                const sx=((t*35)%(W+60))-30, sy=H*.6;
                c.fillStyle='#cc2200';
                c.beginPath();c.arc(sx,sy-11,5,0,6.28);c.fill();
                c.fillRect(sx-4,sy-7,8,10);
                c.strokeStyle='#222';c.lineWidth=2.5;c.lineCap='round';
                c.beginPath();c.moveTo(sx-12,sy+3);c.lineTo(sx+14,sy+3);c.stroke();c.lineCap='butt';
              }}

              // Snowflakes
              if(SNOW){{
                flakes.forEach(f=>{{f.y+=f.s;f.x+=f.d;if(f.y>H){{f.y=-5;f.x=Math.random()*W;}}
                  c.beginPath();c.arc(f.x,f.y,f.r,0,6.28);c.fillStyle='rgba(215,230,255,.75)';c.fill();}});
              }}

              // Status
              const msg=SNOW?'✅ Pistler açık — '+(CANNON?'Suni kar makineleri destekliyor':'Doğal kar yeterli'):'❌ KAR YOK — Dağ çıplak, turizm durdu!';
              const col=SNOW?'rgba(100,200,255,.9)':'rgba(255,80,40,.9)';
              c.font='bold 12px Segoe UI';c.fillStyle=col;c.textAlign='center';c.fillText(msg,W/2,H-10);

              requestAnimationFrame(draw);
            }}
            draw();
            </script>
            """
            components.html(ERC_HTML, height=420)

        st.metric("🎿 Turizm Kapasitesi", f"%{turizm}")
        if kar_yok and not suni_kar:
            st.error("💀 Kar yağmadı ve suni kar yok — turizm sezonu iptal! Yüz milyonlarca lira kayıp!")
        elif kar_yok and suni_kar:
            st.success(f"✅ Kar yağmadı ama {makine_say} suni kar makinesi devreye girdi! Turizm kurtarıldı. Possibilizm!")

    with tab2:
        st.markdown("### ⚡ Dağıtık Enerji Bağımsızlığı")
        col_c2, col_v2 = st.columns([1, 2])
        with col_c2:
            enerji_tipi = st.selectbox("Enerji Kaynağı", ["Yenilenebilir (Güneş + Rüzgar)", "Fosil Yakıt (Kömür)"])
            sebeke_cokme = st.toggle("⛈️ Ana Şebeke Çöktü!", value=False)

        is_renew = "Yenilenebilir" in enerji_tipi
        enerji_uretim = 95 if is_renew else (60 if not sebeke_cokme else 5)
        if is_renew and sebeke_cokme: enerji_uretim = 82

        renew_flag = 1 if is_renew else 0
        crisis_flag = 1 if sebeke_cokme else 0

        with col_v2:
            ENE_HTML = f"""
            <canvas id="ncv" width="700" height="380" style="width:100%;border-radius:16px;background:#080e1a"></canvas>
            <script>
            const cv=document.getElementById('ncv'),c=cv.getContext('2d');
            cv.width=cv.parentElement.clientWidth;cv.height=380;
            const W=cv.width,H=cv.height;let t=0;
            const RENEW={renew_flag},CRISIS={crisis_flag};

            const smoke=[];

            function draw(){{
              t+=.016;c.clearRect(0,0,W,H);

              if(RENEW){{
                // Clean sky
                const sg=c.createLinearGradient(0,0,0,H*.6);
                sg.addColorStop(0,'#081222');sg.addColorStop(1,'#122840');
                c.fillStyle=sg;c.fillRect(0,0,W,H*.6);

                // Sun
                const sr=20+Math.sin(t*1.5)*.8;
                c.beginPath();c.arc(W*.78,38,sr,0,6.28);c.fillStyle='#FFD700';
                c.shadowBlur=30;c.shadowColor='#FFB300';c.fill();c.shadowBlur=0;
                for(let i=0;i<8;i++){{
                  const a=i/8*6.28+t*.4;
                  c.beginPath();c.moveTo(W*.78+Math.cos(a)*(sr+5),38+Math.sin(a)*(sr+5));
                  c.lineTo(W*.78+Math.cos(a)*(sr+14),38+Math.sin(a)*(sr+14));
                  c.strokeStyle='rgba(255,215,0,.5)';c.lineWidth=2;c.stroke();
                }}

                // Ground
                c.fillStyle='#0c1828';c.fillRect(0,H*.6,W,H*.4);

                // Solar panels
                const pC=Math.floor(W/55);
                for(let i=0;i<pC;i++){{
                  const px=10+i*55,py=H*.62;
                  c.fillStyle='#0a1820';c.fillRect(px,py,45,24);
                  c.strokeStyle='#1a4060';c.lineWidth=1;c.strokeRect(px,py,45,24);
                  [15,30].forEach(ox=>{{c.beginPath();c.moveTo(px+ox,py);c.lineTo(px+ox,py+24);c.strokeStyle='#1a4060';c.lineWidth=.5;c.stroke();}});
                  const sh=.25+Math.sin(t*2+i)*.12;
                  c.fillStyle='rgba(80,200,255,'+sh+')';c.fillRect(px+2,py+2,12,6);
                }}

                // Wind turbine
                const tx=40,ty=H*.35;
                c.beginPath();c.moveTo(tx,ty);c.lineTo(tx,H*.6);c.strokeStyle='#7a8fa0';c.lineWidth=3;c.stroke();
                for(let b=0;b<3;b++){{
                  const ba=t*2+b/3*6.28;
                  c.beginPath();c.moveTo(tx,ty);c.lineTo(tx+Math.cos(ba)*35,ty+Math.sin(ba)*35);
                  c.strokeStyle='#aabccc';c.lineWidth=4;c.lineCap='round';c.stroke();c.lineCap='butt';
                }}
                c.beginPath();c.arc(tx,ty,5,0,6.28);c.fillStyle='#c8d8e8';c.fill();

                // Energy flow
                for(let i=0;i<8;i++){{
                  const ep=((t*.8+i*.12)%1);
                  c.beginPath();c.arc(ep*W,H*.66,3,0,6.28);
                  c.fillStyle='rgba(0,255,120,'+(1-ep)+')';c.shadowBlur=8;c.shadowColor='#00ff78';c.fill();c.shadowBlur=0;
                }}

                c.font='bold 12px Segoe UI';c.fillStyle='#00ff9d';c.textAlign='center';
                c.fillText(CRISIS?'⚡ Şebeke çöktü ama güneş+rüzgar ile üretime devam!':'✅ Yenilenebilir enerji — dışa bağımlılık sıfır',W/2,H-10);

              }} else {{
                // Fossil fuel
                const sg=c.createLinearGradient(0,0,0,H);
                sg.addColorStop(0,'#1a0e05');sg.addColorStop(1,'#2a1808');
                c.fillStyle=sg;c.fillRect(0,0,W,H);

                // Factory
                c.fillStyle='#1a1a1a';c.fillRect(W*.3,H*.32,W*.4,H*.68);
                for(let r=0;r<4;r++)for(let cw=0;cw<3;cw++){{
                  const lit=CRISIS?Math.sin(t*8+r+cw)>.5:true;
                  c.fillStyle=lit?'rgba(255,160,40,'+(0.5+Math.sin(t*3+r)*.2)+')':'rgba(10,10,10,.8)';
                  c.fillRect(W*.34+cw*36,H*.4+r*30,22,16);
                }}

                // Chimneys
                [W*.36,W*.5,W*.64].forEach((cx,ci)=>{{
                  c.fillStyle='#141414';c.fillRect(cx,H*.08,18,H*.26);
                  if(Math.random()<.25) smoke.push({{x:cx+9,y:H*.08,op:.5,sz:8+Math.random()*5}});
                }});

                smoke.forEach((sp,i)=>{{
                  sp.y-=1.2;sp.x+=Math.sin(sp.y*.05)*.5;sp.op-=.004;sp.sz+=.18;
                  if(sp.op<=0){{smoke.splice(i,1);return;}}
                  c.beginPath();c.arc(sp.x,sp.y,sp.sz,0,6.28);
                  c.fillStyle='rgba(70,70,70,'+sp.op+')';c.fill();
                }});
                if(smoke.length>100)smoke.splice(0,30);

                c.font='bold 12px Segoe UI';c.fillStyle=CRISIS?'rgba(255,40,40,.9)':'rgba(255,140,40,.85)';c.textAlign='center';
                c.fillText(CRISIS?'⚠ KARARTMA! Fosil yakıt bitti, şehir karanlıkta!':'⚠ Fosil yakıt — CO₂ yüksek, dışa bağımlı',W/2,H-10);
              }}

              requestAnimationFrame(draw);
            }}
            draw();
            </script>
            """
            components.html(ENE_HTML, height=400)

        st.metric("⚡ Enerji Üretimi", f"%{enerji_uretim}")
        if sebeke_cokme and not is_renew:
            st.error("🔴 **Karartma!** Ana şebeke çöktü ve fosil yakıt bitti. Tüm şehir karanlıkta. Dağıtık enerji olmadan yapılamaz!")
        elif sebeke_cokme and is_renew:
            st.success("✅ Şebeke çöktü ama binalar kendi enerjisini güneş panellerinden üretiyor. Hayat devam ediyor!")

    st.markdown("---")
    st.markdown("### 📍 Kayseri Adaptasyon Bilgileri")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("**⛷️ Erciyes Karlama**\n\n185 km² pist alanı, devasa suni kar ağıyla iklime bağımlılık kırıldı.")
    with c2:
        st.info("**🚂 Kuru Liman**\n\nDenize 700 km uzakta ama kuru liman sayesinde ihracat yapılıyor.")
    with c3:
        st.info("**🌸 Don Koruma**\n\nOtomasyonlu pervaneler ile tarımda %70 hasar azalması sağlandı.")
