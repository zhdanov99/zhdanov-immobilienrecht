(function(){
  var root=document.documentElement,$=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};

  /* Kopfzeile: über dem Bild durchsichtig, danach weiß */
  var solid=function(){root.classList.toggle('is-solid',scrollY>24)};solid();addEventListener('scroll',solid,{passive:true});

  /* Menü */
  var mb=$('.menu-btn'),full=matchMedia('(min-width:75em)'),lang=$('.lang');
  function menu(open){root.classList.toggle('menu-open',open);mb.setAttribute('aria-expanded',open);mb.setAttribute('aria-label',open?mb.dataset.zu:mb.dataset.auf);$('main').inert=open;$('.foot').inert=open}
  mb.addEventListener('click',function(){lang.open=false;menu(!root.classList.contains('menu-open'))});
  full.addEventListener('change',function(){if(full.matches)menu(false)});
  addEventListener('pageshow',function(e){if(e.persisted)menu(false)});
  addEventListener('keydown',function(e){if(e.key!=='Escape')return;
    if(lang.open){lang.open=false;$('summary',lang).focus()}
    else if(root.classList.contains('menu-open')){menu(false);mb.focus()}});

  /* Sprachauswahl schließt beim Klick daneben */
  document.addEventListener('click',function(e){if(lang.open&&!lang.contains(e.target))lang.open=false});

  /* Alte Sprungmarken der früheren Einzelseite */
  if($('.s-start')&&/^#(zhdanov|zorn)$/.test(location.hash))location.replace($('.karte').getAttribute('href').split('#')[0]+location.hash);

  /* Daumenleiste: sobald die Knöpfe oben aus dem Bild sind, nicht über dem Aufruf am Ende */
  var bar=$('#bar');
  if(bar&&'IntersectionObserver'in window){
    var a=$('#hero-acts')||$('.top h1'),z=$('.ruf'),f=$('.foot'),seen=new Map(),io=new IntersectionObserver(function(es){es.forEach(function(e){seen.set(e.target,e.isIntersecting)});
      bar.classList.toggle('on',!seen.get(a)&&!(z&&seen.get(z))&&!seen.get(f))});
    [a,z,f].forEach(function(x){x&&io.observe(x)});
  }

  /* Rechtsgebiete: das gerade gelesene Gebiet in der Liste markieren */
  var idx=$$('.index a');
  if(idx.length&&'IntersectionObserver'in window){
    var sp=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)idx.forEach(function(a){a.hash==='#'+e.target.id?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})})},{rootMargin:'-30% 0px -60% 0px'});
    $$('.artikel article').forEach(function(x){sp.observe(x)});
  }

  /* Bewertungen blättern: Pfeile, Pfeiltasten und Wischen; je Schritt so viele Karten, wie zu sehen sind */
  $$('.karussell').forEach(function(k){
    var b=$('.bahn',k),zur=$('.zur',k),vor=$('.vor',k),z=$('.zaehler',k),li=$$('li',b),ruhig=matchMedia('(prefers-reduced-motion:reduce)'),ziel=null,uhr,lauf=0;
    function schritt(){return li[1].getBoundingClientRect().left-li[0].getBoundingClientRect().left}
    function sicht(){return Math.max(1,Math.floor((b.clientWidth+24)/schritt()))}
    function jetzt(){return Math.round(b.scrollLeft/schritt())}
    function ende(){return b.scrollLeft>=b.scrollWidth-b.clientWidth-4}
    function stand(){var n=sicht(),s=Math.ceil(li.length/n),a=ende()?s:Math.min(s,Math.floor(jetzt()/n)+1),t=k.dataset.seite.replace('{a}',a).replace('{b}',s);
      zur.setAttribute('aria-disabled',b.scrollLeft<4);vor.setAttribute('aria-disabled',ende());if(z.textContent!==t)z.textContent=t}
    function halt(){if(lauf)cancelAnimationFrame(lauf);lauf=0;b.style.scrollSnapType=''}
    /* Eigener Lauf statt scrollTo: überall gleich weich; das Einrasten ruht so lange */
    function gleite(x){
      var von=b.scrollLeft,weg=Math.max(0,Math.min(b.scrollWidth-b.clientWidth,x))-von,weiter=lauf,t0;halt();
      if(Math.abs(weg)<1)return;
      if(ruhig.matches){b.scrollLeft=von+weg;return}
      b.style.scrollSnapType='none';
      lauf=requestAnimationFrame(function bild(t){
        t0=t0||t;var p=Math.min(1,(t-t0)/750),e=weiter?1-Math.pow(1-p,3):p<.5?4*p*p*p:1-Math.pow(2-2*p,3)/2;
        b.scrollLeft=von+weg*e;if(p<1)lauf=requestAnimationFrame(bild);else halt()})}
    function geh(d){var n=sicht(),letzte=Math.ceil(li.length/n)-1,i=ziel===null?(ende()?letzte*n:jetzt()):ziel;
      ziel=Math.max(0,Math.min(letzte,d>0?Math.floor(i/n)+1:Math.ceil(i/n)-1))*n;gleite(ziel*schritt())}
    zur.addEventListener('click',function(){geh(-1)});vor.addEventListener('click',function(){geh(1)});
    k.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();geh(e.key==='ArrowRight'?1:-1)}});
    ['pointerdown','touchstart','wheel'].forEach(function(n){b.addEventListener(n,function(){if(lauf){halt();ziel=null}},{passive:true})});
    b.addEventListener('scroll',function(){clearTimeout(uhr);uhr=setTimeout(function(){if(!lauf){ziel=null;stand()}},120)},{passive:true});
    addEventListener('resize',stand);k.classList.add('an');stand();
  });

  /* Formular: Prüfung am Feld; Versand über FormSubmit (formsubmit.co) an die Kanzlei.
     "Gesendet" steht nur da, wenn der Dienst es bestätigt; sonst Telefon und E-Mail. */
  var form=$('#form');if(!form)return;
  function clear(f){f.removeAttribute('aria-invalid');f.removeAttribute('aria-describedby');$('#'+f.id+'-e').textContent=''}
  function thema(){var m=/^#thema=([a-z-]+)$/.exec(location.hash),o=m&&$('option[data-marke="'+m[1]+'"]',form);if(o){$('#thema').value=o.value;clear($('#thema'))}}
  thema();addEventListener('hashchange',thema);
  $$('[data-err]',form).forEach(function(f){f.addEventListener('input',function(){clear(f)})});
  form.addEventListener('submit',function(e){e.preventDefault();var first,st=$('#status'),go=$('button[type=submit]',form),v=function(n){return form.elements[n].value.trim()};
    $$('[data-err]',form).forEach(function(f){clear(f);if(!f.checkValidity()||(f.type!=='checkbox'&&!f.value.trim())){f.setAttribute('aria-invalid','true');f.setAttribute('aria-describedby',f.id+'-e');$('#'+f.id+'-e').textContent=f.dataset.err;first=first||f}});
    st.textContent='';
    if(first)return first.focus();
    st.textContent=form.dataset.s1;go.disabled=true;
    var ab=new AbortController(),uhr=setTimeout(function(){ab.abort()},25000);
    fetch('https://formsubmit.co/ajax/office@zhdanov-kanzlei.de',{method:'POST',signal:ab.signal,headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({
      Name:v('name'),'E-Mail':v('email'),Telefon:v('telefon')||'-',Themenbereich:v('rechtsgebiet'),Sprache:v('sprache'),'Aufmerksam geworden durch':v('quelle'),Nachricht:v('nachricht'),
      _subject:'Anfrage über die Website: '+v('rechtsgebiet'),_replyto:v('email'),_template:'table'})})
      .then(function(r){return r.json().then(function(d){if(!r.ok||String(d.success)!=='true')throw new Error('nicht gesendet')})})
      .then(function(){st.textContent=form.dataset.s2;form.reset()},function(){st.textContent=form.dataset.s3+' ';
        /* Der Dienst antwortet nicht: dieselbe Nachricht im eigenen E-Mail-Programm öffnen */
        var a=document.createElement('a');a.textContent=form.dataset.s4;
        a.href='mailto:office@zhdanov-kanzlei.de?subject='+encodeURIComponent('Anfrage über die Website: '+v('rechtsgebiet'))+'&body='+encodeURIComponent(v('nachricht')+'\n\n'+v('name')+'\n'+v('email')+'\n'+v('telefon'));st.appendChild(a)})
      .then(function(){clearTimeout(uhr);go.disabled=false});
  });
})();
