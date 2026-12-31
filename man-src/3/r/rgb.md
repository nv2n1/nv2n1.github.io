---
title: "rgb(3)"
name: "rgb"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rgb/"
description: "RGB – Single palette entry. Allegro game programming library."
---

<p>RGB – Single palette entry. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct RGB</code></pre><h2>DESCRIPTION</h2>
<pre>   unsigned char r, g, b;
   </pre>
<p>Palette entry. It contains an additional field for the purpose of padding but you should not usually care about it. Read chapter &quot;Palette routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>PALETTE</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>excolmap</b>(3alleg4), <b>exconfig</b>(3alleg4), <b>expal</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>exscroll</b>(3alleg4), <b>exshade</b>(3alleg4), <b>extrans</b>(3alleg4), <b>extruec</b>(3alleg4)</p>
