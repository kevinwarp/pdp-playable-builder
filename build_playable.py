#!/usr/bin/env python3
"""
AppLovin PDP playable builder — turns any product page into a single-file
HTML5 playable (color-picker game + pack-the-bag game + end card).

Usage:
  1. Put compressed product images in an img/ dir next to this script
     (one JPEG per colorway, named <Color>.jpg, plus Lifestyle.jpg).
     640px, JPEG q60-70. Keep total under ~2.5MB so base64 stays under 5MB.
  2. Edit CONFIG below.
  3. python3 build_playable.py <output.html>

See PLAYBOOK.md for the full step-by-step (data pull, image prep, QA).
"""
import base64, os, sys

# ============================= CONFIG — EDIT PER BRAND =============================
CONFIG = {
	# Copy
	'eyebrow':      'Latico Leathers &middot; Est. 1984',   # small caps line, intro
	'brand_short':  'Latico Leathers',                      # end-card eyebrow
	'headline':     'The Callie Sling.<br>Handcrafted full&#8209;grain leather.',
	'intro_cta':    'Style Yours',
	'step1_title':  'Pick your leather',
	'step2_title':  'Everything fits. Try it.',
	'product_name': 'Callie',                               # -> "Your Callie, in Oxblood"
	'price':        '$245',
	'price_sub':    'Free shipping &middot; Lifetime craftsmanship',
	'feats':        '100% full-grain leather &middot; Handcrafted in small batches<br>Wear it 3 ways: sling, crossbody, shoulder',
	'shop_cta':     'Shop Now',

	# Clickthrough
	'base_url':     'https://laticoleathers.com/products/callie-sling-crossbody',
	'utm':          'utm_source=applovin&utm_medium=playable&utm_campaign=callie_playable',

	# Colorways: (display name, swatch hex, shopify variant id, img filename stem)
	# First entry = default selected (use the variant from the brief/PDP link).
	'colors': [
		('Oxblood', '#5e1f24', '40751391408226', 'Oxblood'),
		('Cognac',  '#a05c2b', '40254818484322', 'Cognac'),
		('Black',   '#1c1c1e', '40744799043682', 'Black'),
		('Denim',   '#39506b', '40413962305634', 'Denim'),
		('Grass',   '#4a5d3a', '51854976549232', 'Grass'),
		('Oat',     '#cbb79b', '40440578441314', 'Oat'),
	],

	# Brand palette (swap per brand; keep contrast: accent vs accent_text)
	'palette': {
		'bg':          '#f6f1ea',  # page background
		'ink':         '#2b1d14',  # main text
		'muted':       '#8a6a4f',  # eyebrows, hints
		'accent':      '#5e1f24',  # buttons, icons, swatch ring base
		'accent_text': '#f6f1ea',  # text on accent
		'gold':        '#b98a4e',  # selected-swatch ring
		'intro_bg':    '#241610',  # intro backdrop behind lifestyle photo
		'intro_gold':  '#d8b98d',  # intro eyebrow
		'body_soft':   '#5a4433',  # end-card feature text
		'italic':      '#6b4a2f',  # color-name italic
	},

	# Pack-game items: 4 keys from ICONS below (phone, cards, pen, shades,
	# keys, lipstick, wallet, bottle) — pick what matches the product story.
	'items': ['phone', 'cards', 'pen', 'shades'],
}
# ===================================================================================

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

ICON_LIB = {
	'phone':   '<svg viewBox="0 0 24 24"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><line x1="10.5" y1="18.5" x2="13.5" y2="18.5"/></svg>',
	'cards':   '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="12" rx="2"/><line x1="3" y1="10.5" x2="21" y2="10.5"/></svg>',
	'pen':     '<svg viewBox="0 0 24 24"><path d="M4 20l2.5-7L17 2.5 21.5 7 11 17.5 4 20z"/><line x1="6.5" y1="13" x2="11" y2="17.5"/></svg>',
	'shades':  '<svg viewBox="0 0 24 24"><circle cx="7" cy="14" r="4"/><circle cx="17" cy="14" r="4"/><path d="M11 14h2M3 14l-1-4h20l-1 4"/></svg>',
	'keys':    '<svg viewBox="0 0 24 24"><circle cx="8" cy="8" r="4.5"/><path d="M11 11l9 9M16 16l2.5-2.5M18.5 18.5L21 16"/></svg>',
	'lipstick':'<svg viewBox="0 0 24 24"><rect x="9" y="10" width="6" height="11" rx="1"/><path d="M10.5 10V5.5L13.5 3v7"/></svg>',
	'wallet':  '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M16 12h5v4h-5a2 2 0 010-4z"/></svg>',
	'bottle':  '<svg viewBox="0 0 24 24"><path d="M10 2h4M10.5 2v4l-2.5 3v11a1.5 1.5 0 001.5 1.5h5a1.5 1.5 0 001.5-1.5V9l-2.5-3V2"/></svg>',
}

def b64(stem):
	with open(os.path.join(SCRIPT_DIR, 'img', stem + '.jpg'), 'rb') as f:
		return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

def main():
	out = sys.argv[1]
	C = CONFIG
	P = C['palette']

	imgs = {stem: b64(stem) for _, _, _, stem in C['colors']}
	lifestyle = b64('Lifestyle')

	colors_js = ',\n'.join(
		f'{{name:"{n}",hex:"{h}",vid:"{v}",img:IMG["{stem}"]}}' for n, h, v, stem in C['colors'])
	img_js = ',\n'.join(f'"{s}":"{imgs[s]}"' for _, _, _, s in C['colors'])
	icons_js = ',\n'.join(f"{k}:'{ICON_LIB[k]}'" for k in C['items'])
	n_items = len(C['items'])

	html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<title>__BRAND_SHORT__ — Playable</title>
<script src="mraid.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
html,body{width:100%;height:100%;overflow:hidden;background:__bg__;font-family:Georgia,'Times New Roman',serif;color:__ink__}
#stage{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
.scene{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;pointer-events:none;transition:opacity .45s ease}
.scene.on{opacity:1;pointer-events:auto}
.eyebrow{font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:.28em;text-transform:uppercase;color:__muted__}
h1{font-size:clamp(26px,7vw,40px);font-weight:400;line-height:1.15;text-align:center}
h2{font-size:clamp(20px,5.5vw,30px);font-weight:400;text-align:center}
.btn{font-family:Helvetica,Arial,sans-serif;font-size:15px;letter-spacing:.14em;text-transform:uppercase;background:__accent__;color:__accent_text__;border:none;border-radius:999px;padding:16px 42px;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.3)}
.btn:active{transform:scale(.96)}
.pulse{animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}
#s-intro{background:__intro_bg__}
#s-intro .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
#s-intro .inner{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;gap:18px;padding:24px;text-align:center;color:__accent_text__}
#s-intro h1{color:__accent_text__}
#s-intro .eyebrow{color:__intro_gold__}
#s-color .inner{display:flex;flex-direction:column;align-items:center;gap:10px;width:100%;max-width:420px;padding:18px}
#bagwrap{position:relative;width:min(64vw,46vh);aspect-ratio:1}
#bagwrap img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;border-radius:14px;transition:opacity .35s ease}
#colorname{font-style:italic;font-size:18px;color:__italic__;height:24px}
#swatches{display:flex;gap:14px;margin:6px 0 4px}
.sw{width:44px;height:44px;border-radius:50%;border:3px solid transparent;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.25);transition:transform .15s}
.sw.sel{border-color:__gold__;transform:scale(1.15)}
.hint{font-family:Helvetica,Arial,sans-serif;font-size:12px;letter-spacing:.08em;color:__muted__;text-transform:uppercase}
#s-pack .inner{display:flex;flex-direction:column;align-items:center;gap:12px;width:100%;max-width:420px;padding:18px}
#packbag{width:min(52vw,36vh);aspect-ratio:1;object-fit:contain;border-radius:14px}
#items{display:flex;gap:18px;margin-top:6px}
.item{width:58px;height:58px;border-radius:14px;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,.15);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:transform .5s cubic-bezier(.5,-.3,.3,1.4),opacity .5s}
.item svg{width:32px;height:32px;stroke:__accent__;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.item.gone{transform:translateY(-26vh) scale(.15);opacity:0;pointer-events:none}
#packmeter{font-family:Helvetica,Arial,sans-serif;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:__muted__}
#s-end .inner{display:flex;flex-direction:column;align-items:center;gap:10px;width:100%;max-width:420px;padding:20px;text-align:center}
#endbag{width:min(50vw,32vh);aspect-ratio:1;object-fit:contain;border-radius:14px}
.price{font-size:22px}
.price .free{font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:__muted__;display:block;margin-top:2px}
.feats{font-family:Helvetica,Arial,sans-serif;font-size:12.5px;line-height:1.7;color:__body_soft__}
#minicta{position:fixed;top:14px;right:14px;z-index:50;font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:.12em;text-transform:uppercase;background:__accent__;color:__accent_text__;border:none;border-radius:999px;padding:9px 16px;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .3s}
#minicta.on{opacity:1;pointer-events:auto}
.cf{position:fixed;width:9px;height:14px;top:-20px;z-index:60;pointer-events:none}
@media (orientation:landscape) and (max-height:520px){
 #bagwrap{width:34vh}#packbag{width:30vh}#endbag{width:26vh}
 h1{font-size:24px}h2{font-size:19px}.btn{padding:12px 30px;font-size:13px}
 .scene .inner{gap:6px !important}
}
</style>
</head>
<body>
<div id="stage">
 <section class="scene on" id="s-intro">
  <img class="bgimg" src="__LIFESTYLE__" alt="">
  <div class="inner">
   <div class="eyebrow">__EYEBROW__</div>
   <h1>__HEADLINE__</h1>
   <button class="btn pulse" onclick="go('s-color')">__INTRO_CTA__</button>
  </div>
 </section>
 <section class="scene" id="s-color">
  <div class="inner">
   <div class="eyebrow">Step 1 of 2</div>
   <h2>__STEP1_TITLE__</h2>
   <div id="bagwrap"><img id="bagA" src="" alt="product"><img id="bagB" src="" alt="" style="opacity:0"></div>
   <div id="colorname"></div>
   <div id="swatches"></div>
   <div class="hint" id="colorhint">Tap a swatch</div>
   <button class="btn" id="colornext" onclick="go('s-pack')" style="visibility:hidden">That&rsquo;s the one</button>
  </div>
 </section>
 <section class="scene" id="s-pack">
  <div class="inner">
   <div class="eyebrow">Step 2 of 2</div>
   <h2>__STEP2_TITLE__</h2>
   <img id="packbag" src="" alt="product">
   <div id="items"></div>
   <div id="packmeter">Tap the items to pack them &middot; 0 / __N_ITEMS__</div>
  </div>
 </section>
 <section class="scene" id="s-end">
  <div class="inner">
   <div class="eyebrow">__BRAND_SHORT__</div>
   <h2 id="endtitle"></h2>
   <img id="endbag" src="" alt="product">
   <div class="price">__PRICE__ <span class="free">__PRICE_SUB__</span></div>
   <div class="feats">__FEATS__</div>
   <button class="btn pulse" onclick="cta()">__SHOP_CTA__</button>
  </div>
 </section>
</div>
<button id="minicta" onclick="cta()">Shop &rarr;</button>
<script>
var IMG={
__IMG_JS__
};
var COLORS=[
__COLORS_JS__
];
var BASE_URL="__BASE_URL__";
var N_ITEMS=__N_ITEMS__;
var state={color:COLORS[0],tried:0,packed:0,started:false};

function boot(){
 if(state.started)return; state.started=true;
 initColor(); initPack();
}
function whenViewable(fn){
 if(!window.mraid){fn();return;}
 function onReady(){
  if(mraid.isViewable&&mraid.isViewable()){fn();}
  else{mraid.addEventListener('viewableChange',function h(v){if(v){mraid.removeEventListener('viewableChange',h);fn();}});}
 }
 if(mraid.getState&&mraid.getState()==='loading'){mraid.addEventListener('ready',onReady);}else{onReady();}
}

function go(id){
 var s=document.querySelectorAll('.scene');
 for(var i=0;i<s.length;i++){s[i].classList.remove('on');}
 document.getElementById(id).classList.add('on');
 if(id!=='s-intro'){document.getElementById('minicta').classList.add('on');}
 if(id==='s-end'){document.getElementById('minicta').classList.remove('on');}
 if(id==='s-pack'){document.getElementById('packbag').src=state.color.img;}
}

var frontA=true;
function initColor(){
 var sw=document.getElementById('swatches');
 COLORS.forEach(function(c,i){
  var b=document.createElement('button');
  b.className='sw'+(i===0?' sel':'');
  b.style.background=c.hex;
  b.setAttribute('aria-label',c.name);
  b.onclick=function(){pick(c,b);};
  sw.appendChild(b);
 });
 document.getElementById('bagA').src=state.color.img;
 document.getElementById('colorname').textContent=state.color.name;
}
function pick(c,btn){
 if(c.name===state.color.name)return;
 state.color=c; state.tried++;
 var sel=document.querySelectorAll('.sw');
 for(var i=0;i<sel.length;i++){sel[i].classList.remove('sel');}
 btn.classList.add('sel');
 var a=document.getElementById('bagA'),b=document.getElementById('bagB');
 var showEl=frontA?b:a, hideEl=frontA?a:b;
 showEl.src=c.img; showEl.style.opacity=1; hideEl.style.opacity=0; frontA=!frontA;
 document.getElementById('colorname').textContent=c.name;
 if(state.tried>=1){
  document.getElementById('colornext').style.visibility='visible';
  document.getElementById('colorhint').textContent='Nice choice';
 }
}

var ICONS={
__ICONS_JS__
};
function initPack(){
 var wrap=document.getElementById('items');
 Object.keys(ICONS).forEach(function(k){
  var d=document.createElement('div');
  d.className='item'; d.innerHTML=ICONS[k];
  d.onclick=function(){packItem(d);};
  wrap.appendChild(d);
 });
}
function packItem(el){
 if(el.classList.contains('gone'))return;
 el.classList.add('gone');
 state.packed++;
 document.getElementById('packmeter').textContent='Tap the items to pack them · '+state.packed+' / '+N_ITEMS;
 if(state.packed>=N_ITEMS){
  document.getElementById('packmeter').textContent='Packed. Zipped. Ready.';
  confetti();
  setTimeout(showEnd,900);
 }
}

function showEnd(){
 document.getElementById('endbag').src=state.color.img;
 document.getElementById('endtitle').textContent='Your __PRODUCT_NAME__, in '+state.color.name;
 go('s-end');
}
function confetti(){
 var hues=COLORS.map(function(c){return c.hex;});
 for(var i=0;i<36;i++){
  var p=document.createElement('div');
  p.className='cf';
  p.style.left=(Math.random()*100)+'vw';
  p.style.background=hues[i%hues.length];
  p.style.borderRadius=(i%2?'50%':'2px');
  var dur=1.4+Math.random()*1.2, delay=Math.random()*.4;
  p.style.transition='transform '+dur+'s cubic-bezier(.2,.6,.4,1) '+delay+'s, opacity .4s '+((dur+delay)-.4)+'s';
  document.body.appendChild(p);
  (function(p){requestAnimationFrame(function(){requestAnimationFrame(function(){
   p.style.transform='translateY(110vh) rotate('+(Math.random()*720-360)+'deg)';
   p.style.opacity='0';
  });});setTimeout(function(){p.remove();},(dur+delay)*1000+200);})(p);
 }
}

function cta(){
 var url=BASE_URL+'?variant='+state.color.vid+'&__UTM__';
 if(window.mraid&&typeof mraid.open==='function'){mraid.open(url);}
 else{window.open(url,'_blank');}
}

/* boot LAST so every function/var above is assigned (var assignments do not hoist) */
whenViewable(boot);
setTimeout(boot,1500); /* fallback if mraid never fires in browser preview */
</script>
</body>
</html>
'''

	subs = {
		'__LIFESTYLE__': lifestyle,
		'__IMG_JS__': img_js,
		'__COLORS_JS__': colors_js,
		'__ICONS_JS__': icons_js,
		'__N_ITEMS__': str(n_items),
		'__EYEBROW__': C['eyebrow'],
		'__BRAND_SHORT__': C['brand_short'],
		'__HEADLINE__': C['headline'],
		'__INTRO_CTA__': C['intro_cta'],
		'__STEP1_TITLE__': C['step1_title'],
		'__STEP2_TITLE__': C['step2_title'],
		'__PRODUCT_NAME__': C['product_name'],
		'__PRICE__': C['price'],
		'__PRICE_SUB__': C['price_sub'],
		'__FEATS__': C['feats'],
		'__SHOP_CTA__': C['shop_cta'],
		'__BASE_URL__': C['base_url'],
		'__UTM__': C['utm'],
	}
	for k, v in P.items():
		subs['__' + k + '__'] = v
	for k, v in subs.items():
		html = html.replace(k, v)

	assert '__' + 'bg' + '__' not in html
	with open(out, 'w') as f:
		f.write(html)
	mb = len(html) / 1024 / 1024
	print(f'wrote {out}  {len(html)} bytes = {mb:.2f} MB' + ('  ⚠ OVER 5MB — recompress images!' if mb > 5 else ''))

if __name__ == '__main__':
	main()
