---
title: "displayfont(1)"
name: "displayfont"
section: "1"
letter: "d"
url: "/docs/linux/man/1-displayfont/"
description: "displayfont – display linux console font"
---

<p>displayfont – display linux console font</p> <h2>SYNOPSIS</h2>
<pre><code>displayfont [-8|-14|-16] [-k[eep]] [font]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>displayfont</b> program displays given <b>font</b> on console; if <b>font</b> is omitted, displays current font. All characters are shown, regardless of their possible special meaning. The program hardly attempts to restore original console state, font and unicode mapping after usage. 512-character fonts are handled as well.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-8</b>, <b>-14</b>, <b>-16</b></dt> 
<dd>Select font size for files in codepage format (<b>.cp</b>).</dd> 
<dt><b>-keep</b></dt> 
<dd>Do not restore original font and unicode mapping. May be abbreviated to <b>-k</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-console/">console</a></b>(4), <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8), <b><a href="/docs/linux/man/8-showconsolefont/">showconsolefont</a></b>(8).</p> <h2>BUGS</h2>
<p>Linux-specific; was not tested on non-i386 systems.</p> <h2>AUTHOR</h2>
<p>Cyril Slobin &lt;slobin@iname.com&gt;</p>

<pre>        Public Domain
        Made on Earth
</pre>
