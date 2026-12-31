#!/usr/bin/env python3
"""Build the English+Mandarin program without altering the other four."""
GRAMMAR_JS='/* Teacher Mido: recorded lesson audio for mobile browsers. */\n(function(){\n  "use strict";\n  var script=document.currentScript, variant=script.getAttribute("data-variant");\n  var offline=window.MIDO_OFFLINE_AUDIO||null;\n  var base=offline?"":new URL("./",script.src).href;\n  var bilingual=variant!=="english", other=variant==="chinese"?"zh":"ar";\n  var preferRecorded=true;\n  var player=document.createElement("audio");\n  player.preload="none";player.setAttribute("playsinline","");player.setAttribute("webkit-playsinline","");player.volume=1;\n  player.style.display="none";document.body.appendChild(player);\n  var oldStop=window.stopVoice,oldPlay=window.playVoice,oldStatus=window.setVoiceStatus,oldBind=window.bindVoice;\n  var serial=0,now=null,lastNative=null;\n  function msg(en,ar,zh){return variant==="arabic"?en+" • "+ar:variant==="chinese"?en+" • "+zh:en}\n  function status(s){oldStatus(s)}\n  function sync(){if(bilingual)window.syncAllVoice();else window.syncVoice()}\n  function clearPlayer(){serial++;now=null;player.onplaying=player.onended=player.onerror=player.onwaiting=null;try{player.pause();player.removeAttribute("src");player.load()}catch(e){}}\n  window.stopVoice=function(){clearPlayer();lastNative=null;oldStop.apply(this,arguments)};\n  function finish(token,s){if(token!==serial)return;clearPlayer();oldStop();status(s)}\n  function active(lang){if(bilingual)window.activeVoice=lang;window.currentSpeech=player;sync()}\n  function path(lang,n){var key=(variant==="english"?"full":lang)+"/"+("000"+n).slice(-3)+".mp3";return offline?offline[key]:base+key}\n  function recorded(lang,n){\n    window.stopVoice();var token=++serial;now={lang:lang,n:n};active(lang);\n    status(msg("Loading recorded audio…","جاري تحميل الصوت المسجّل…","正在加载录音…"));\n    player.src=path(lang,n);player.playbackRate=state.slow?0.78:1;\n    try{player.preservesPitch=true;player.webkitPreservesPitch=true}catch(e){}\n    player.onplaying=function(){if(token===serial)status(msg("Playing natural recorded voice","الصوت يعمل الآن","正在播放录音"))};\n    player.onwaiting=function(){if(token===serial)status(msg("Loading audio…","جاري تحميل الصوت…","正在加载音频…"))};\n    player.onended=function(){finish(token,msg("Finished — tap to listen again","انتهى الصوت — اضغط للاستماع مرة أخرى","播放结束，点击重听"))};\n    function fail(){finish(token,msg("Audio could not start. Tap again or open in Chrome.","تعذّر تشغيل الصوت. اضغط عليه مرة أخرى أو افتح الرابط في Chrome.","无法播放，请重试或在 Chrome 中打开。"))}\n    player.onerror=fail;\n    try{var promise=player.play();if(promise&&promise.catch)promise.catch(fail)}catch(e){fail()}\n  }\n  function getLang(id){return bilingual?(id==="playerEn"?"en":other):"en"}\n  function matchedVoice(lang){try{return speechSynthesis.getVoices().some(function(v){return String(v.lang||"").toLowerCase().split(/[-_]/)[0]===lang})}catch(e){return false}}\n  window.playVoice=function(id){\n    var lang=getLang(id),n=Number(state.cur);if(n<1||n>120||!n)return;\n    if(now&&now.lang===lang){window.stopVoice();status(msg("Stopped","تم الإيقاف","已停止"));return}\n    if(preferRecorded||!matchedVoice(lang)){recorded(lang,n);return}\n    if(lastNative&&lastNative.lang===lang&&window.currentSpeech){window.stopVoice();status(msg("Stopped","تم الإيقاف","已停止"));return}\n    oldPlay.apply(this,arguments);lastNative={lang:lang,n:n};\n  };\n  window.setVoiceStatus=function(s){\n    if(lastNative&&/Voice unavailable|Voice not available/i.test(s)){\n      var x=lastNative;preferRecorded=true;recorded(x.lang,x.n);return\n    }\n    oldStatus(s)\n  };\n  window.bindVoice=function(){\n    oldBind.apply(this,arguments);\n    var b=document.getElementById("slowBtn");\n    if(b)b.onclick=function(){state.slow=!state.slow;this.textContent="🐢 Slow "+(state.slow?"ON":"OFF");this.className="voiceBtn vSlow"+(state.slow?" on":"");if(now){player.playbackRate=state.slow?0.78:1}else if(lastNative&&window.currentSpeech){var x=lastNative;window.stopVoice();window.playVoice(x.lang==="en"?"playerEn":variant==="chinese"?"playerZh":"playerAr")}};\n    var el=document.getElementById("voiceStatus");\n    if(el&&!document.getElementById("midoVoiceMode")){\n      var toggle=document.createElement("button");toggle.id="midoVoiceMode";toggle.type="button";toggle.className="voiceBtn";toggle.style.cssText="display:block;margin:8px auto 4px;min-height:38px;font-size:14px;padding:7px 12px";\n      function label(){toggle.textContent=preferRecorded?msg("Use device voice (optional)","استخدام صوت الجهاز (اختياري)","使用设备语音（可选）"):msg("Use recorded voice","استخدام الصوت المسجّل","使用录音")}\n      label();\n      toggle.onclick=function(){window.stopVoice();preferRecorded=!preferRecorded;label();status(preferRecorded?msg("Recorded audio selected","تم اختيار الصوت المسجّل","已选择录音"):msg("Device voice selected; recorded audio available if needed","تم اختيار صوت الجهاز، والصوت المسجّل متاح عند الحاجة","已选择设备语音，必要时会使用录音"))};\n      el.insertAdjacentElement("afterend",toggle);\n    }\n  };\n  if(document.getElementById("voiceEn"))window.bindVoice(state.cur);\n  var download=document.getElementById("offlineBtn");\n  if(download&&!offline)download.onclick=function(){var a=document.createElement("a");a.href=new URL("offline.html",location.href).href;a.download="Mido Grammar "+variant+" - Android.html";document.body.appendChild(a);a.click();a.remove()};\n  if(download&&offline)download.onclick=function(){var a=document.createElement("a");a.href=location.href;a.download="Mido Grammar "+variant+" - Android.html";document.body.appendChild(a);a.click();a.remove()};\n  window.addEventListener("pagehide",function(){window.stopVoice()});\n})();\n'
from pathlib import Path
import argparse,base64,json,re,subprocess,tempfile,shutil
p=argparse.ArgumentParser()
p.add_argument('mode',choices=['render','assemble','plan'])
p.add_argument('--site',default='site')
p.add_argument('--voices',default='overlay-voices')
p.add_argument('--models',default='models')
p.add_argument('--shard',type=int,default=0)
p.add_argument('--shards',type=int,default=4)
a=p.parse_args()
site=Path(a.site).resolve();out=Path(a.voices).resolve()
html_path=site/'grammar-chinese'/'index.html'
html=html_path.read_text(encoding='utf-8')
topics=json.JSONDecoder().raw_decode(html[re.search(r'var TOPICS\s*=\s*',html).end():])[0]
assert len(topics)==120
def en(t): return t['en']+'. '+t['rule']+' '+t['ex1']+' '+t['ex2']
def zh(t): return t['zh']+'。'+t['ruleZh']+'。例如：'+t['ex1zh']+'。'+t['ex2zh']
jobs=[(lang,i+1,fn(t)) for i,t in enumerate(topics) for lang,fn in [('en',en),('zh',zh)]]
assert len(jobs)==240
def dest(l,n):return out/l/f'{n:03d}.mp3'
if a.mode=='plan':
    print('Jobs:',len(jobs))
    print('First Chinese:',zh(topics[0]))
    print('First English:',en(topics[0]))
    raise SystemExit(0)
if a.mode=='render':
    import numpy as np
    import soundfile as sf
    import sherpa_onnx as so
    from kokoro_onnx import Kokoro
    model_dir=Path(a.models).resolve()
    kokoro=Kokoro(str(model_dir/'kokoro-v1.0.int8.onnx'),str(model_dir/'voices-v1.0.bin'))
    assert 'am_michael' in kokoro.get_voices()
    m=model_dir/'vits-melo-tts-zh_en'
    vits=so.OfflineTtsVitsModelConfig(model=str(m/'model.onnx'),lexicon=str(m/'lexicon.txt'),tokens=str(m/'tokens.txt'),dict_dir=str(m/'dict'),length_scale=1.04)
    model=so.OfflineTtsModelConfig(vits=vits,num_threads=3,provider='cpu',debug=False)
    config=so.OfflineTtsConfig(model=model,rule_fsts=','.join(str(m/x) for x in ['number.fst','date.fst','phone.fst']),max_num_sentences=3)
    assert config.validate()
    mandarin=so.OfflineTts(config)
    lexicon={line.split()[0].lower() for line in (m/'lexicon.txt').read_text(encoding='utf-8').splitlines() if line.strip()}
    # Split the 120 lessons, not individual languages, evenly across four runners.
    part=[job for job in jobs if (job[1]-1)%a.shards==a.shard]
    for i,(lang,num,t) in enumerate(part,1):
        filename=dest(lang,num);filename.parent.mkdir(parents=True,exist_ok=True)
        if filename.exists() and filename.stat().st_size>1000:continue
        if lang=='en':
            t=t.replace('→',' becomes ').replace('•',', ').replace(' + ',' plus ').replace(' / ',' or ')
            t=re.sub(r'\b(\d+)(am|pm)\b',lambda m:m.group(1)+' '+m.group(2).upper(),t,flags=re.I)
            t=re.sub(r'(?<!\w)-(es|ies|s|ed|ing)\b',lambda m: {'s':' S','es':' E S','ies':' I E S','ed':' E D','ing':' I N G'}[m.group(1)],t)
            samples,sr=kokoro.create(t,voice='am_michael',speed=0.96,lang='en-us')
        else:
            # Melo is trained for mixed Mandarin and English; keep Chinese punctuation.
            t=t.replace('→',' 变为 ').replace('•','，').replace(' + ',' 加 ').replace(' / ',' 或 ')
            t=re.sub(r'[。！？]{2,}','。',t)
            # For Latin expressions absent from Melo's lexicon, spell individual letters,
            # so suffixes and grammatical abbreviations are not silently dropped.
            def latin(mo):
                w=mo.group(0)
                if w.lower() in lexicon:return w
                if len(w)<=4 and w.isascii():return ' '.join(w.upper())
                return w
            t=re.sub(r'(?<![A-Za-z])[A-Za-z]+(?![A-Za-z])',latin,t)
            audio=mandarin.generate(t,sid=0,speed=0.95)
            samples,sr=audio.samples,audio.sample_rate
        assert sr>=16000 and len(samples)>sr*0.2,(lang,num,'empty audio')
        pcm=np.asarray(samples,dtype=np.float32)
        assert np.all(np.isfinite(pcm)) and np.max(np.abs(pcm))>0.005,(lang,num,'silent audio')
        with tempfile.TemporaryDirectory() as temp:
            wav=Path(temp)/'speech.wav'
            sf.write(wav,pcm,sr,subtype='PCM_16')
            subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',str(wav),'-af','highpass=f=65,alimiter=limit=0.95','-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','64k',str(filename)],check=True)
        assert filename.stat().st_size>1000
        if i%10==0:print(f'Shard {a.shard}: {i}/{len(part)}',flush=True)
    assert all(dest(l,n).exists() for l,n,t in part)
    print('Completed',len(part),'natural voice clips.',flush=True)
    raise SystemExit(0)
# Install all 240 validated files in a new cache-busting directory.
for lang,num,_ in jobs:
    f=dest(lang,num)
    assert f.is_file() and f.stat().st_size>1000,f
voice_dir=site/'voice-bilingual'
shutil.copytree(out,voice_dir,dirs_exist_ok=True)
(voice_dir/'grammar-voice.js').write_text(GRAMMAR_JS,encoding='utf-8')
(voice_dir/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf-8')
# Only change the Chinese edition's voice helper, preserving all lesson content.
html=re.sub(r'''<script\b[^>]*src=["'][^"']*grammar-voice\.js[^"']*["'][^>]*>\s*</script>''','',html,flags=re.I)
marker='<script src="../voice-bilingual/grammar-voice.js?v=natural-en-zh-v1" data-variant="chinese"></script>'
html=html.replace('Voice uses the device’s installed language voices.','Natural English and Mandarin recordings work without installed device voices.').replace('语音使用设备已安装的语言语音。','自然英语和普通话录音，无需安装设备语音。')
assert '</body>' in html
html=html.replace('</body>',marker+'\n</body>',1)
html_path.write_text(html,encoding='utf-8')
data={}
for lang,n,_ in jobs:
    f=dest(lang,n)
    data[f'{lang}/{n:03d}.mp3']='data:audio/mpeg;base64,'+base64.b64encode(f.read_bytes()).decode('ascii')
inline='<script>window.MIDO_OFFLINE_AUDIO='+json.dumps(data,separators=(',',':'))+';</script><script data-variant="chinese">'+GRAMMAR_JS+'</script>'
off=html.replace(marker,inline)
teacher=html_path.parent/'teacher.jpg'
if teacher.exists():off=off.replace('teacher.jpg','data:image/jpeg;base64,'+base64.b64encode(teacher.read_bytes()).decode('ascii'))
(html_path.parent/'offline.html').write_text(off,encoding='utf-8')
print('240 recordings validated. Only grammar-chinese was modified.',flush=True)
