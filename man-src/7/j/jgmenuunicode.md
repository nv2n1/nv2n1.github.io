---
title: "jgmenuunicode(7)"
name: "jgmenuunicode"
section: "7"
letter: "j"
url: "/docs/linux/man/7-jgmenuunicode/"
description: "jgmenuunicode – An overview of jgmenu unicode usage"
---

<p>jgmenuunicode – An overview of jgmenu unicode usage</p> <h2>INTRODUCTION</h2>
<p>Unicode characters can be displayed by jgmenu. They can be used in:</p>
<dl> 
<dt>•</dt> 
<dd>CSV data</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Widgets</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>Config file</dd>
</dl>
<p>Throughout this document, unicode code points will be referred to by writing u+ followed by their hexadecimal number. In examples, u+1234 will be used.</p> <h2>UNICODE CHARACTERS IN TERMINAL</h2>
<p>Terminals handle unicode differently. For full support, avoid xterm and urxvt, and opt for something libvte based such as sakura or gnome-terminal. In a terminal, you can produce a unicode character by issuing</p>
<dl> 
 
<dd> <pre>printf '%b' '\\u1234'
    </pre> </dd>
</dl>
<p>In libvte terminals, you can press ctrl+shift+u and then enter the hex sequence.</p> <h2>UNICODE CHARACTERS IN VIM</h2>
<p>Whilst in insert mode, press ctrl+V and then type u1234.</p>
<p>Use the command ga to show the hex value of the character under the cursor.</p> <h2>VARIATION SELECTORS</h2>
<p>Some unicode characters can be rendered as either emoji or text. Special invisible unicode characters called variation selectors can be used to force either presentation. Append with the text presentation selector (u+fe0e) or emoji presentation selector (u+fe0f), to force text or emoji respectively. For example:</p>
<p>u+1f50d u+fe0f 🔍</p>
<p>u+1f50d u+fe0e 🔍︎</p> <h2>USEFUL CHARACTERS FOR BUILDING MENUS</h2> <h3>SEARCH</h3>
<p>u+2315 ⌕</p>
<p>u+26b2 ⚲</p>
<p>u+1c04 ᰄ</p> <h3>ARROWS</h3>
<p>u+2192 →</p>
<p>u+203a ›</p>
<p>u+25b6 ▶</p>
<p>u+2794 ➔</p>
<p>u+2799 ➙</p>
<p>u+279b ➛</p>
<p>u+279c ➜</p>
<p>u+279d ➝</p>
<p>u+279e ➞</p>
<p>u+279f ➟</p>
<p>u+27a0 ➠</p>
<p>u+27a1 ➡</p>
<p>u+27a2 ➢</p>
<p>u+27a3 ➣</p>
<p>u+27a4 ➤</p>
<p>u+27a5 ➥</p>
<p>u+27a6 ➦</p>
<p>u+21a6 ↦</p>
<p>u+21d2 ⇒</p>
<p>u+21dd ⇝</p>
<p>u+21e2 ⇢</p>
<p>u+21e5 ⇥</p>
<p>u+21e8 ⇨</p>
<p>u+21fe ⇾</p>
<p>u+27ad ➭</p>
<p>u+27ae ➮</p>
<p>u+27af ➯</p>
<p>u+27b1 ➱</p>
<p>u+27b2 ➲</p>
<p>u+27ba ➺</p>
<p>u+27bc ➼</p>
<p>u+27bd ➽</p>
<p>u+27be ➾</p> <h2>AUTHORS</h2>
<p>Johan Malm.</p>
