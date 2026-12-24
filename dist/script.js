const el = id => document.getElementById(id);
const menuButton = document.querySelector('.hamburger');
const nav = el('menu');
function toggleMenu(open) {
  menuButton.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('open', open);
}
menuButton.addEventListener('click', () => toggleMenu(!nav.classList.contains('open')));
document.addEventListener('click', e => {
  if (!menuButton.contains(e.target)) toggleMenu(false);
});
document.addEventListener('keydown', e => {
  if (e.key==='Escape' && nav.classList.contains('open')) {toggleMenu(false); menuButton.focus();}
});
document.addEventListener('focusin', e => {
  if (!nav.contains(e.target) && !menuButton.contains(e.target)) toggleMenu(false);
});
const options = {
  'Phone':['Screen damage','Battery','Charging port','Camera','Won’t turn on','Other'],
  'Laptop or desktop':['Won’t start','Screen damage','Battery','Slow performance','Storage or RAM','Other'],
  'Tablet':['Screen damage','Battery','Charging port','Won’t turn on','Other'],
  'Other electronics':['Power issue','Physical damage','Board diagnostics','Other']
};
const examples = {'Phone':'iPhone 13','Laptop or desktop':'Lenovo ThinkPad T14','Tablet':'iPad Air','Other electronics':'Device name and model number'};
const dialog=el('quote'), device=el('device'), form=el('repair-form'), model=el('model'), details=el('details'), review=el('review'), summary=el('summary');
function selected() {
  return [...el('issues').querySelectorAll('[aria-pressed=true]')].map(btn=>btn.textContent);
}
function requiredDetails() {
  const value=selected();
  details.required=!value.length||value.includes('Other');
  details.setCustomValidity('');
  el('optional').textContent=details.required?'':'(optional)';
}
function makeOptions(part) {
  const types=options[device.value]||[];
  el('choices').hidden=!types.length;
  el('issues').replaceChildren();
  types.forEach(type => {
    const btn=document.createElement('button');
    btn.type='button';
    btn.setAttribute('aria-pressed',String(type===part));
    btn.textContent=type;
    btn.addEventListener('click',()=>{
      btn.setAttribute('aria-pressed',String(btn.getAttribute('aria-pressed')!=='true'));
      requiredDetails();
    });
    el('issues').append(btn);
  });
  model.placeholder='e.g. '+(examples[device.value]||'iPhone 13');
  requiredDetails();
}
device.addEventListener('change',()=>makeOptions());
function editing() {
  form.hidden=false;
  review.hidden=true;
  el('dialog-title').textContent='Repair enquiry';
  el('result').textContent='';
  dialog.scrollTop=0;
}
function openQuote(kind,part) {
  if (kind && device.value!==kind) {
    form.reset(); device.value=kind;model.setCustomValidity('');makeOptions(part);
  } else if (part) makeOptions(part);
  editing();
  dialog.showModal();
}
document.querySelectorAll('[data-start],[data-kind],[data-part]').forEach(button=>{
  const {kind,part}=button.dataset;
  button.setAttribute('aria-haspopup','dialog');
  button.addEventListener('click',()=>openQuote(part?'Phone':kind,part));
});
dialog.querySelector('.close').onclick=()=>dialog.close();
dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
for(const field of [model,details])field.addEventListener('input',()=>field.setCustomValidity(''));
form.addEventListener('submit',e=>{
  e.preventDefault();
  for(const field of [model,details])if(field.required&&!field.value.trim()){
    field.setCustomValidity('Please enter a few words here.');field.reportValidity();return;
  }
  const faults=selected().join(', ');
  summary.textContent=['Hi Omar, could I get a repair quote for my '+model.value.trim()+'?', 'Device: '+device.value, faults?'Issue: '+faults:'',details.value.trim()].filter(Boolean).join('\n\n');
  form.hidden=true;review.hidden=false;
  el('dialog-title').textContent='Review your request';
  dialog.scrollTop=0;el('copy').focus();
});
el('edit').onclick=()=>{editing();model.focus({preventScroll:true});};
el('copy').onclick=async()=>{
  try{await navigator.clipboard.writeText(summary.textContent);el('result').textContent='Copied to clipboard.';}
  catch{const range=document.createRange();range.selectNodeContents(summary);const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);el('result').textContent='Text selected. Use your device’s Copy command.';}
};
el('download').onclick=()=>{
  const link=document.createElement('a');
  const url=URL.createObjectURL(new Blob([summary.textContent],{type:'text/plain;charset=utf-8'}));
  link.href=url;link.download='ATS-repair-request.txt';document.body.appendChild(link);link.click();link.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
};
