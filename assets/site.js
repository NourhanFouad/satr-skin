'use strict';
const bar=document.querySelector('header');
const observe=()=>bar.classList.toggle('tight',scrollY>85);
addEventListener('scroll',observe,{passive:true});observe();
const form=document.querySelector('#order');
if(form){
 const choose=form.elements.namedItem('item');
 const item=new URLSearchParams(location.search).get('item');
 if([...choose.options].some(x=>x.value===item))choose.value=item;
 form.addEventListener('submit',e=>{
  e.preventDefault();
  const view=document.querySelector('#preview');
  view.textContent=['طلب سطر (تجريبي)', 'الصنف: '+choose.selectedOptions[0].textContent, 'العدد: '+form.elements.qty.value].filter(Boolean).join('\n');
  view.hidden=false;view.focus();
 });
}
