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
