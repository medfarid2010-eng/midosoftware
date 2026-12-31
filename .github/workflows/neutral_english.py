#!/usr/bin/env python3
"""
Generate consistent, neutral US English narration for the four learning apps.
Preserve the Arabic and Chinese audio engine and the games unchanged.
"""
GRAMMAR_JS='/* Teacher Mido: recorded lesson audio for mobile browsers. */\n(function(){\n  "use strict";\n  var script=document.currentScript, variant=script.getAttribute("data-variant");\n  var offline=window.MIDO_OFFLINE_AUDIO||null;\n  var base=offline?"":new URL("./",script.src).href;\n  var bilingual=variant!=="english", other=variant==="chinese"?"zh":"ar";\n  var preferRecorded=true;\n  var player=document.createElement("audio");\n  player.preload="none";player.setAttribute("playsinline","");player.setAttribute("webkit-playsinline","");player.volume=1;\n  player.style.display="none";document.body.appendChild(player);\n  var oldStop=window.stopVoice,oldPlay=window.playVoice,oldStatus=window.setVoiceStatus,oldBind=window.bindVoice;\n  var serial=0,now=null,lastNative=null;\n  function msg(en,ar,zh){return variant==="arabic"?en+" • "+ar:variant==="chinese"?en+" • "+zh:en}\n  function status(s){oldStatus(s)}\n  function sync(){if(bilingual)window.syncAllVoice();else window.syncVoice()}\n  function clearPlayer(){serial++;now=null;player.onplaying=player.onended=player.onerror=player.onwaiting=null;try{player.pause();player.removeAttribute("src");player.load()}catch(e){}}\n  window.stopVoice=function(){clearPlayer();lastNative=null;oldStop.apply(this,arguments)};\n  function finish(token,s){if(token!==serial)return;clearPlayer();oldStop();status(s)}\n  function active(lang){if(bilingual)window.activeVoice=lang;window.currentSpeech=player;sync()}\n  function path(lang,n){var key=(variant==="english"?"full":lang)+"/"+("000"+n).slice(-3)+".mp3";return offline?offline[key]:base+key}\n  function recorded(lang,n){\n    window.stopVoice();var token=++serial;now={lang:lang,n:n};active(lang);\n    status(msg("Loading recorded audio…","جاري تحميل الصوت المسجّل…","正在加载录音…"));\n    player.src=path(lang,n);player.playbackRate=state.slow?0.78:1;\n    try{player.preservesPitch=true;player.webkitPreservesPitch=true}catch(e){}\n    player.onplaying=function(){if(token===serial)status(msg("Playing natural recorded voice","الصوت يعمل الآن","正在播放录音"))};\n    player.onwaiting=function(){if(token===serial)status(msg("Loading audio…","جاري تحميل الصوت…","正在加载音频…"))};\n    player.onended=function(){finish(token,msg("Finished — tap to listen again","انتهى الصوت — اضغط للاستماع مرة أخرى","播放结束，点击重听"))};\n    function fail(){finish(token,msg("Audio could not start. Tap again or open in Chrome.","تعذّر تشغيل الصوت. اضغط عليه مرة أخرى أو افتح الرابط في Chrome.","无法播放，请重试或在 Chrome 中打开。"))}\n    player.onerror=fail;\n    try{var promise=player.play();if(promise&&promise.catch)promise.catch(fail)}catch(e){fail()}\n  }\n  function getLang(id){return bilingual?(id==="playerEn"?"en":other):"en"}\n  function matchedVoice(lang){try{return speechSynthesis.getVoices().some(function(v){return String(v.lang||"").toLowerCase().split(/[-_]/)[0]===lang})}catch(e){return false}}\n  window.playVoice=function(id){\n    var lang=getLang(id),n=Number(state.cur);if(n<1||n>120||!n)return;\n    if(now&&now.lang===lang){window.stopVoice();status(msg("Stopped","تم الإيقاف","已停止"));return}\n    if(preferRecorded||!matchedVoice(lang)){recorded(lang,n);return}\n    if(lastNative&&lastNative.lang===lang&&window.currentSpeech){window.stopVoice();status(msg("Stopped","تم الإيقاف","已停止"));return}\n    oldPlay.apply(this,arguments);lastNative={lang:lang,n:n};\n  };\n  window.setVoiceStatus=function(s){\n    if(lastNative&&/Voice unavailable|Voice not available/i.test(s)){\n      var x=lastNative;preferRecorded=true;recorded(x.lang,x.n);return\n    }\n    oldStatus(s)\n  };\n  window.bindVoice=function(){\n    oldBind.apply(this,arguments);\n    var b=document.getElementById("slowBtn");\n    if(b)b.onclick=function(){state.slow=!state.slow;this.textContent="🐢 Slow "+(state.slow?"ON":"OFF");this.className="voiceBtn vSlow"+(state.slow?" on":"");if(now){player.playbackRate=state.slow?0.78:1}else if(lastNative&&window.currentSpeech){var x=lastNative;window.stopVoice();window.playVoice(x.lang==="en"?"playerEn":variant==="chinese"?"playerZh":"playerAr")}};\n    var el=document.getElementById("voiceStatus");\n    if(el&&!document.getElementById("midoVoiceMode")){\n      var toggle=document.createElement("button");toggle.id="midoVoiceMode";toggle.type="button";toggle.className="voiceBtn";toggle.style.cssText="display:block;margin:8px auto 4px;min-height:38px;font-size:14px;padding:7px 12px";\n      function label(){toggle.textContent=preferRecorded?msg("Use device voice (optional)","استخدام صوت الجهاز (اختياري)","使用设备语音（可选）"):msg("Use recorded voice","استخدام الصوت المسجّل","使用录音")}\n      label();\n      toggle.onclick=function(){window.stopVoice();preferRecorded=!preferRecorded;label();status(preferRecorded?msg("Recorded audio selected","تم اختيار الصوت المسجّل","已选择录音"):msg("Device voice selected; recorded audio available if needed","تم اختيار صوت الجهاز، والصوت المسجّل متاح عند الحاجة","已选择设备语音，必要时会使用录音"))};\n      el.insertAdjacentElement("afterend",toggle);\n    }\n  };\n  if(document.getElementById("voiceEn"))window.bindVoice(state.cur);\n  var download=document.getElementById("offlineBtn");\n  if(download&&!offline)download.onclick=function(){var a=document.createElement("a");a.href=new URL("offline.html",location.href).href;a.download="Mido Grammar "+variant+" - Android.html";document.body.appendChild(a);a.click();a.remove()};\n  if(download&&offline)download.onclick=function(){var a=document.createElement("a");a.href=location.href;a.download="Mido Grammar "+variant+" - Android.html";document.body.appendChild(a);a.click();a.remove()};\n  window.addEventListener("pagehide",function(){window.stopVoice()});\n})();\n'
CLASSIC_JS='(function(){\n  "use strict";\n  var base=new URL("./",document.currentScript.src).href;\n  var extra=EXTRA_RECORDINGS;\n  Object.keys(extra).forEach(function(key){MIDO_CLIP_FILES[key]=base+"classic/"+extra[key]});\n  var recordedFirst=true;\n  if(!recordedFirst)return;\n  var audio=document.createElement("audio");audio.preload="none";audio.setAttribute("playsinline","");audio.setAttribute("webkit-playsinline","");audio.style.display="none";document.body.appendChild(audio);\n  var oldStop=window.stopVoice,oldNext=window.playNextClip;\n  window.PREFER_CLIPS=true;\n  function cancel(){audio.onended=audio.onerror=audio.onplaying=null;try{audio.pause();audio.removeAttribute("src");audio.load()}catch(e){}}\n  window.stopVoice=function(){cancel();return oldStop.apply(this,arguments)};\n  window.playNextClip=function(){\n    var item=midoQueue.shift();\n    if(!item){var cb=midoDoneCb;midoDoneCb=null;if(cb)cb();return}\n    if(item.device){speakDevice(item.device,function(){window.playNextClip()});return}\n    var file=MIDO_CLIP_FILES[item.clip],tk=++midoClipToken;\n    function advance(){if(tk!==midoClipToken)return;cancel();window.playNextClip()}\n    function fail(){\n      if(tk!==midoClipToken)return;cancel();\n      if(!item.retryAudio){item.retryAudio=true;midoQueue.unshift(item);oldNext();return}\n      advance()\n    }\n    audio.src=file;audio.onended=advance;audio.onerror=fail;\n    try{var p=audio.play();if(p&&p.catch)p.catch(fail)}catch(e){fail()}\n  };\n  window.addEventListener("pagehide",function(){window.stopVoice()});\n})();\n'

from pathlib import Path
import argparse, base64, json, os, re, subprocess, tempfile, hashlib, sys
parser=argparse.ArgumentParser()
parser.add_argument('mode',choices=['render','assemble','plan'])
parser.add_argument('--site',default='site')
parser.add_argument('--shard',type=int,default=0)
parser.add_argument('--shards',type=int,default=8)
parser.add_argument('--models',default='models')
args=parser.parse_args()
site=Path(args.site).resolve()
out=site/'voice-natural-en'
def var(s,name):
    return json.JSONDecoder().raw_decode(s[re.search(r'var '+name+r'\s*=\s*',s).end():])[0]
def read(p):return p.read_text(encoding='utf-8')
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s,encoding='utf-8')
def key(s):return ' '.join(re.sub('[^a-z0-9 ]',' ',s.lower()).split())
variants={'grammar-arabic':'arabic','grammar-chinese':'chinese','grammar-english':'english'}
topics={d:var(read(site/d/'index.html'),'TOPICS') for d in variants}
full=var(read(site/'grammar-english'/'index.html'),'FULL')
ar=topics['grammar-arabic'];zh=topics['grammar-chinese'];en=topics['grammar-english']
assert all(len(v)==120 for v in topics.values()) and len(full)==120
def enbrief(t):return t['en']+'. '+t['rule']+' '+t['ex1']+' '+t['ex2']
assert [enbrief(t) for t in ar]==[enbrief(t) for t in zh]
texts={
'en':[enbrief(t) for t in ar],
'ar':[t['ar']+'. '+t['ruleAr']+' مثال: '+t['ex1ar']+' '+t['ex2ar'] for t in ar],
'zh':[t['zh']+'。'+t['ruleZh']+' 例如：'+t['ex1zh']+'。'+t['ex2zh'] for t in zh],
'full':[t['en']+'. '+(full[str(t['n'])].get('u') or t['rule'])+'. '+'. '.join(full[str(t['n'])].get('r',[]))+'. Examples. '+t['ex1']+' '+t['ex2']+' '+' '.join(full[str(t['n'])].get('e',[])) for t in en]
}
jobs=[]
for lang,items in texts.items():
    for n,t in enumerate(items,1):jobs.append((lang,t,f'{lang}/{n:03d}.mp3'))

classic=read(site/'mido-classic'/'index.html')
clips=var(classic,'MIDO_CLIP_FILES');aliases=var(classic,'MIDO_CLIP_ALIASES')
alltexts=[a for t in var(classic,'TOPICS') for a in [t['t'],t['q'],t['a'],t['q2'],t['a2'],*[w[1] for w in t['w']]]]
alltexts+=['Hello! I am Teacher Mido!','Which picture is missing?','Well done! Great listening!','Well done! You are a super star!','Well done! You matched everything!','Well done! Balloon pop star!','Well done! Great eyes!','Well done!','Try again.']
# Preserve original spellings, contractions, and punctuation where known.
raw={key(t):t for t in alltexts}
def restore(k):
    s=raw.get(k,k)
    if k not in raw:
        for a,b in [('don t',"don't"),('doesn t',"doesn't"),('didn t',"didn't"),('can t',"can't"),('i m',"I'm"),('i ve',"I've"),('it s',"it's"),('we re',"we're"),('they re',"they're"),('you re',"you're"),('what s',"what's"),('isn t',"isn't"),('aren t',"aren't"),('won t',"won't"),('let s',"let's")]:
            s=re.sub(r'\b'+a+r'\b',b,s)
        s=re.sub(r'\bi\b','I',s)
    return s.strip()
extra={}
for k in sorted(set(clips)|set(raw)):
    if k in aliases and aliases[k] in clips:continue
    p=hashlib.sha256(k.encode()).hexdigest()[:16]+'.mp3'
    extra[k]=p
    jobs.append(('classic',restore(k),'classic/'+p))
assert len(extra)>=len(clips)-1
# Normalize only symbols whose literal spoken form would be misleading.
def normalize(t):
    t=t.replace('→',' becomes ').replace('•',', ').replace(' + ',' plus ').replace(' / ',' or ')
    t=re.sub(r'(?<!\w)-(es|ies|s|ed|ing)\b',lambda m: {'s':' S','es':' E S','ies':' I E S','ed':' E D','ing':' I N G'}[m.group(1)],t)
    t=re.sub(r'\b(\d+)(am|pm)\b',lambda m:m.group(1)+' '+m.group(2).upper()+'.',t,flags=re.I)
    t=re.sub(r'\.{2,}','.',t)
    # Keep the original course examples and rules, only normalize punctuation.
    return t.strip()

if args.mode=='plan':
    from collections import Counter
    print('Expected files:',dict(Counter(j[0] for j in jobs)))
    for i in range(args.shards):
        part=jobs[i::args.shards]
        print(i,len(part),sum(len(x[1].split()) for x in part))
    sys.exit(0)

if args.mode=='render':
    from kokoro_onnx import Kokoro
    import soundfile as sf
    import numpy as np
    model_dir=Path(args.models)
    kokoro=Kokoro(str(model_dir/'kokoro-v1.0.int8.onnx'),str(model_dir/'voices-v1.0.bin'))
    assert 'am_michael' in kokoro.get_voices()
    part=jobs[args.shard::args.shards]
    for idx,(lang,t,rel) in enumerate(part,1):
        target=out/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            wav=Path(tmp)/'audio.wav'
            if lang in ('ar','zh'):
                # Exactly the same speech settings as the last working Android release.
                t=t.replace('→',' to ').replace('•',', ').replace(' + ',' plus ').replace(' / ',' or ')
                voice={'ar':'ar+m3','zh':'cmn'}[lang]
                speed='145' if lang=='zh' else '150'
                subprocess.run(['espeak-ng','-v',voice,'-b','1','-s',speed,'-p','48','-g','3','-a','140','-w',str(wav),'--stdin'],input=t.encode('utf-8'),check=True,stdout=subprocess.DEVNULL)
                audio_filter='highpass=f=80,alimiter=limit=0.9';rate='22050';bitrate='32k'
            else:
                t=normalize(t)
                # Sentence-aware chunking keeps every clause in long grammar lessons.
                sentences=re.split(r'(?<=[.!?;])\s+',t)
                pieces=[];buf=''
                for sentence in sentences:
                    for part in re.findall(r'.{1,240}(?:\s+|$)|.{1,240}',sentence):
                        if buf and len(buf)+len(part)>240:
                            pieces.append(buf.strip());buf=''
                        buf=(buf+' '+part).strip()
                if buf:pieces.append(buf)
                chunks=[];sr=24000
                for piece in pieces:
                    if not piece.strip():continue
                    sample,sr=kokoro.create(piece,voice='am_michael',speed=0.96,lang='en-us')
                    if len(sample):chunks.append(np.asarray(sample,dtype=np.float32))
                assert chunks,(lang,t)
                pause=np.zeros(int(sr*0.12),dtype=np.float32)
                samples=np.concatenate([j for i,c in enumerate(chunks) for j in ([pause,c] if i else [c])])
                assert len(samples)>sr*0.05,(lang,t)
                sf.write(wav,samples,sr,subtype='PCM_16')
                audio_filter='highpass=f=65,alimiter=limit=0.95';rate='24000';bitrate='64k'
            assert wav.stat().st_size>1000,(lang,t)
            subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',str(wav),'-af',audio_filter,'-ac','1','-ar',rate,'-c:a','libmp3lame','-b:a',bitrate,str(target)],check=True)
            assert target.stat().st_size>1000,(lang,t)
        if idx%20==0:print(f'Shard {args.shard} rendered {idx}/{len(part)} clips',flush=True)
    print(f'Shard {args.shard} complete: {len(part)} files',flush=True)
    sys.exit(0)

# Assemble only after all shards have succeeded and every audio file exists.
for lang,t,rel in jobs:
    target=out/rel
    assert target.is_file() and target.stat().st_size>1000,rel
write(out/'grammar-voice.js',GRAMMAR_JS)
write(out/'classic-voice.js',CLASSIC_JS.replace('EXTRA_RECORDINGS',json.dumps(extra,ensure_ascii=False)))
write(out/'robots.txt','User-agent: *\nDisallow: /\n')
for d,variant in variants.items():
    p=site/d/'index.html';html=read(p)
    marker='<script src="../voice-natural-en/grammar-voice.js?v=natural-en-v4" data-variant="'+variant+'"></script>'
    html=html.replace('Voice uses the device’s installed language voices.','Recorded voices work without a device voice.').replace('Voice uses the available English language voice on your device.','Clear recorded English works without a device voice.')
    html=html.replace('</body>',marker+'\n</body>',1)
    write(p,html)
    langs={'arabic':['en','ar'],'chinese':['en','zh'],'english':['full']}[variant]
    data={}
    for lg in langs:
        for f in sorted((out/lg).glob('*.mp3')):
            data[lg+'/'+f.name]='data:audio/mpeg;base64,'+base64.b64encode(f.read_bytes()).decode('ascii')
    inline='<script>window.MIDO_OFFLINE_AUDIO='+json.dumps(data,separators=(',',':'))+';</script><script data-variant="'+variant+'">'+GRAMMAR_JS+'</script>'
    off=html.replace(marker,inline)
    teacher=site/d/'teacher.jpg'
    if teacher.exists():off=off.replace('teacher.jpg','data:image/jpeg;base64,'+base64.b64encode(teacher.read_bytes()).decode('ascii'))
    write(site/d/'offline.html',off)
for d,rel in [('mido-classic','../'),('','./')]:
    p=site/d/'index.html'
    if not p.exists():continue
    html=read(p)
    if 'MIDO_CLIP_FILES' not in html:continue
    marker='<script src="'+rel+'voice-natural-en/classic-voice.js?v=natural-en-v4"></script>'
    write(p,html.replace('</body>',marker+'\n</body>',1))
    sw=site/d/'sw.js'
    if sw.exists():
        txt=read(sw)
        txt=re.sub(r"(const CACHE\s*=\s*['\"][^'\"]+?)(['\"])",r"\1-natural-en-v4\2",txt,count=1)
        write(sw,txt)
print('All',len(jobs),'audio assets verified. Games left unchanged.',flush=True)
