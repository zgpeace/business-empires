"use strict";
// Shared with the main zgpeace homepage, on the same origin. The stored
// preference never leaves the browser. No theme is saved unless explicitly selected.
(() => {
  const root = document.documentElement;
  const key = "zgpeace.home.theme";
  const preference = matchMedia("(prefers-color-scheme: dark)");
  function load() {
    try {
      const saved=localStorage.getItem(key);
      if(saved==="light"||saved==="dark") return saved;
    } catch {}
    return "";
  }
  let explicit=load();
  function apply() {
    const dark=explicit ? explicit==="dark" : preference.matches;
    if(explicit) root.dataset.theme=explicit; else delete root.dataset.theme;
    root.classList.toggle("night",dark);
    const button=document.getElementById("theme");
    if(button) {
      button.textContent=dark?"☀":"☾";
      button.setAttribute("aria-label",dark?"切换浅色模式":"切换深色模式");
      button.setAttribute("title",dark?"切换浅色模式":"切换深色模式");
    }
  }
  apply();
  preference.addEventListener("change",apply);
  window.addEventListener("storage",event=>{if(event.key===key||event.key===null){explicit=load();apply();}});
  document.addEventListener("DOMContentLoaded",()=>{
    const button=document.getElementById("theme");
    if(button) button.addEventListener("click",()=>{
      explicit=root.classList.contains("night")?"light":"dark";
      try {localStorage.setItem(key,explicit);} catch {}
      apply();
    });
    apply();
  });
})();
