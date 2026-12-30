"use strict";
(() => {
  const data = window.REFLECTIVE_DATA;
  const get = id => document.getElementById(id);
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = String(text);
    return n;
  };
  if (!data || !data.papers || !data.topics) {
    get("list").append(el("p","warning","Catalog data did not load. Open the full wiki index above."));
    return;
  }
  const topics = new Map(data.topics.map(t => [t.id,t]));
  const byId = new Map(data.papers.map(p => [p.id,p]));
  const colors = {harness:"var(--harness)",skills:"var(--skills)",weights:"var(--weights)",memory:"var(--memory)",environment:"var(--environment)",research:"var(--research)",evaluation:"var(--evaluation)",unclassified:"var(--unclassified)"};
  const modes = {frozen:"Frozen model",trained:"Weights trained",mixed:"Mixed adaptation",unknown:"Classification pending"};
  const topicName = id => topics.get(id)?.name || "Classification pending";
  const label = (id, txt) => {
    const t = el("span","tag",txt || topicName(id));
    t.style.setProperty("--topic-color",colors[id] || colors.unclassified);
    return t;
  };
  const link = (caption,url,cls) => {
    const a = el("a",cls,caption); a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer"; return a;
  };
  let saved = new Set();
  try { const stored = JSON.parse(localStorage.getItem("reflectiveLoopSaved") || "[]"); if(Array.isArray(stored)) saved = new Set(stored.filter(id=>byId.has(id))); } catch(e) {}
  let selected = data.papers[0]?.id || null;
  let topic = "all", onlySaved = false;
  const counts = Object.fromEntries(data.topics.map(t => [t.id,data.papers.filter(p=>p.topic===t.id).length]));
  const formatDate = d => new Date(d+"T12:00:00Z").toLocaleDateString("en-US",{month:"short",day:"numeric",year:"numeric",timeZone:"UTC"});
  get("paperCount").textContent = data.papers.length;
  get("topicCount").textContent = data.topics.filter(t=>t.id!=="unclassified" && counts[t.id]>0).length;
  get("trainingCount").textContent = data.papers.filter(p=>p.mode==="trained"||p.mode==="mixed").length;
  get("latestDate").textContent = formatDate(data.lastRetrieved);
  function topicGrid() {
    const g = get("topicGrid");g.replaceChildren();
    const max = Math.max(1,...Object.values(counts));
    for(const t of data.topics) {
      if(t.id==="unclassified" && !counts[t.id]) continue;
      const b = el("button","topic"); b.type="button";
      b.style.setProperty("--topic-color",colors[t.id] || colors.unclassified);
      b.setAttribute("aria-pressed",String(topic===t.id));
      const heading = el("div","topic-title");heading.append(el("strong","",t.name),el("b","",counts[t.id]));
      const bar=el("div","bar");bar.setAttribute("aria-hidden","true");const fill=el("span");
      fill.style.setProperty("--bar-width",String(counts[t.id]/max*100)+"%");bar.append(fill);
      b.append(heading,el("div","topic-description",t.description),bar);
      b.addEventListener("click",()=>{topic=topic===t.id?"all":t.id;render();get("papers").scrollIntoView({block:"start"});});
      g.append(b);
    }
  }
  const normalize = t => String(t || "").toLowerCase().normalize("NFKC");
  const records = data.papers.map(p=>({...p,search:normalize([p.title,p.authors,p.version,p.summary,topicName(p.topic),p.tags.join(" "),modes[p.mode],...Object.values(p.detail).flat()].join(" ")),titleSearch:normalize(p.title+" "+p.authors+" "+p.tags.join(" "))}));
  function matching() {
    const terms=normalize(get("query").value).split(/\s+/).filter(Boolean);
    const mode=get("mode").value, sort=get("sort").value;
    const list=records.filter(p=>(topic==="all"||p.topic===topic)&&(mode==="all"||p.mode===mode)&&(!onlySaved||saved.has(p.id))&&terms.every(t=>p.search.includes(t)));
    const rank=p=>terms.reduce((s,t)=>s+(p.titleSearch.includes(t)?5:0)+(normalize(p.summary).includes(t)?2:0),0);
    const recent=(a,b)=>b.retrieved.localeCompare(a.retrieved)||b.version.localeCompare(a.version);
    if(sort==="title") list.sort((a,b)=>a.title.localeCompare(b.title));
    else if(sort==="version") list.sort((a,b)=>b.version.localeCompare(a.version));
    else if(sort==="relevance"||terms.length&&sort==="recent") list.sort((a,b)=>rank(b)-rank(a)||recent(a,b));
    else list.sort(recent);
    return list;
  }
  function toggleSave(id) {
    if(saved.has(id))saved.delete(id);else saved.add(id);
    try { localStorage.setItem("reflectiveLoopSaved",JSON.stringify([...saved])); }catch(e){}
    // Only re-render if filtering on saved; otherwise keep keyboard focus.
    if(onlySaved){render();return;}
    document.querySelectorAll("[data-save]").forEach(b=>{
      if(b.dataset.save===id){
        b.setAttribute("aria-pressed",String(saved.has(id)));
        b.setAttribute("aria-label",(saved.has(id)?"Remove saved paper: ":"Save paper: ")+byId.get(id).title);
        b.textContent=saved.has(id)?"★":"☆";
      }
    });
    get("savedFilter").textContent="☆ Saved ("+saved.size+")";
  }
  function card(p) {
    const c=el("article","paper-card"+(selected===p.id?" is-selected":""));c.setAttribute("role","listitem");
    const inner=el("div");inner.append(label(p.topic));inner.append(el("span","mode-tag",modes[p.mode]));
    const h=el("h3");const b=el("button","",p.title);b.type="button";b.setAttribute("aria-current",selected===p.id?"true":"false");b.dataset.paper=p.id;
    b.addEventListener("click",()=>{
      selected=p.id;document.querySelectorAll(".paper-card").forEach(row=>row.classList.toggle("is-selected",row.querySelector("[data-paper]")?.dataset.paper===selected));document.querySelectorAll("[data-paper]").forEach(btn=>btn.setAttribute("aria-current",String(btn.dataset.paper===selected)));
      detail(p); if(matchMedia("(max-width:760px)").matches){get("detail").scrollIntoView({block:"start"});get("detail").focus({preventScroll:true});}
      try{history.replaceState(null,"","#paper="+encodeURIComponent(p.id));}catch(e){}
    });h.append(b);inner.append(h);
    let authors=p.authors.split(";");const name=authors.length>2?authors[0]+" et al.":p.authors;
    inner.append(el("div","paper-meta",name+" • "+p.year+" • "+p.version),el("p","paper-summary",p.summary));
    const star=el("button","save-paper",saved.has(p.id)?"★":"☆");star.type="button";star.dataset.save=p.id;star.setAttribute("aria-label",(saved.has(p.id)?"Remove saved paper: ":"Save paper: ")+p.title);star.setAttribute("aria-pressed",String(saved.has(p.id)));star.addEventListener("click",()=>toggleSave(p.id));c.append(inner,star);return c;
  }
  function detail(p) {
    const d=get("detail");d.replaceChildren();if(!p){d.append(el("p","","No paper matches the current filters."));return;}
    const back=el("button","outline mobile-detail-close","Back to paper list");back.type="button";back.addEventListener("click",()=>{get("papers").scrollIntoView({block:"start"});get("query").focus({preventScroll:true});});d.append(back);
    d.append(label(p.topic),el("span","mode-tag",modes[p.mode]),el("h2","",p.title),el("div","detail-meta",p.authors),el("div","detail-meta",p.version+" • "+p.pages+" PDF pages • Retrieved "+formatDate(p.retrieved)),el("p","detail-summary",p.summary));
    const links=el("div","detail-links");links.append(link("Read pinned PDF ↗",p.pdf,"primary"),link("Wiki note ↗",p.wiki,"outline"),link("Source review ↗",p.source,"outline"));
    const save=el("button","save-paper",saved.has(p.id)?"★":"☆");save.type="button";save.dataset.save=p.id;save.setAttribute("aria-pressed",String(saved.has(p.id)));save.setAttribute("aria-label",(saved.has(p.id)?"Remove saved paper: ":"Save paper: ")+p.title);save.addEventListener("click",()=>toggleSave(p.id));links.append(save);d.append(links);
    const tags=el("div","mini-tags");p.tags.forEach(t=>tags.append(el("span","",t)));d.append(tags);
    const body=el("div","detail-body");
    for(const [heading,parts] of Object.entries(p.detail)) {
      body.append(el("h3","",heading));
      for(const part of parts) body.append(el("p",heading==="Limitations"?"warning":"",part));
    }
    body.append(el("p","caption","Summaries are derived from the PDF-grounded wiki. Use the source review and pinned PDF to inspect detailed citations and protocol context."));
    d.append(body);
  }
  function render(){
    topicGrid();const papers=matching();if(!papers.some(p=>p.id===selected))selected=papers[0]?.id||null;
    get("list").replaceChildren(...papers.map(card));get("empty").hidden=!!papers.length;
    get("activeFilter").textContent=papers.length+" of "+data.papers.length+" papers"+(topic!=="all"?" | "+topicName(topic):"")+(onlySaved?" | Saved only":"");
    get("savedFilter").setAttribute("aria-pressed",String(onlySaved));get("savedFilter").textContent="☆ Saved ("+saved.size+")";detail(byId.get(selected));
  }
  function reset(){topic="all";onlySaved=false;get("query").value="";get("mode").value="all";get("sort").value="recent";render();}
  get("query").addEventListener("input",render);get("mode").addEventListener("change",render);get("sort").addEventListener("change",render);
  get("savedFilter").addEventListener("click",()=>{onlySaved=!onlySaved;render();});
  get("reset").addEventListener("click",reset);get("emptyReset").addEventListener("click",reset);
  get("allTopics").addEventListener("click",()=>{topic="all";render();get("papers").scrollIntoView({block:"start"});});
  const hash=location.hash.match(/^#paper=(.+)$/);
  if(hash){try{const id=decodeURIComponent(hash[1]);if(byId.has(id))selected=id;}catch(e){}}
  render();
})();
