"use strict";
const key="business-empires.read.v1";
const b=document.querySelector("#mark-read");
function get(){try{return JSON.parse(localStorage.getItem(key))||[]}catch{return []}}
function update(){const on=get().includes(b.dataset.path);b.textContent=on?"已读 ✓（点击取消）":"标为已读";b.setAttribute("aria-pressed",String(on))}
if(b){update();b.addEventListener("click",()=>{let rows=get();rows=rows.includes(b.dataset.path)?rows.filter(r=>r!==b.dataset.path):[...rows,b.dataset.path];try{localStorage.setItem(key,JSON.stringify(rows));update()}catch{b.textContent="浏览器未允许本地保存"}})}
const d=document.querySelector("#image-dialog");
if(d){d.querySelector("button").addEventListener("click",()=>d.close());document.querySelectorAll(".prose img").forEach(img=>{img.tabIndex=0;img.setAttribute("role","button");img.setAttribute("aria-label","放大 "+(img.alt||"图片"));const open=()=>{const target=d.querySelector("img");target.src=img.currentSrc||img.src;target.alt=img.alt;d.showModal()};img.addEventListener("click",open);img.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();open()}})})}
