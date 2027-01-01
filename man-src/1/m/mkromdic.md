---
title: "mkromdic(1)"
name: "mkromdic"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkromdic/"
description: "mkromdic – To compile romaji-kana conversion table"
---

<p>mkromdic – To compile romaji-kana conversion table</p> <h2>SYNOPSYS</h2>
<p><b>mkromdic [<i>options</i> ¡Ä] <i>file</i></b></p> <h2>DESCRIPTION</h2>
<p><i>mkromdic</i> compiles a text file <i>file</i>, which defines the translation rule between romaji and kana. In addition to the following <i>options</i>, it is possible to pass <a href="/docs/linux/man/1-cpp/">cpp</a>(1) options.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-m</dt> 
<dd>Add ``SOKUON'' rules to the obsolete format table which were used in Canna 1.2.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>mkromdic romaji.kpdef
romaji.kp is created.</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpp/">cpp</a>(1), <a href="/docs/linux/man/1-dpromdic/">dpromdic</a>(1)</p>
