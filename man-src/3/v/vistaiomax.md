---
title: "VistaIOMax(3)"
name: "vistaiomax"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiomax/"
description: "VistaIOMax, VistaIOMin – return the maximum or minimum of two values"
---

<p>VistaIOMax, VistaIOMin – return the maximum or minimum of two values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
type VistaIOMax (type a, type b)
type VistaIOMin (type a, type b)
where type is a numeric type.</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>a</i>, <i>b</i></dt> 
<dd>Two numeric arguments.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOMax</b> returns the maximum of its two arguments.</p>
<p><b>VistaIOMin</b> returns the minimum of its two arguments.</p>
<p>Both are defined as macros in <b>&lt;vistaio.h&gt;</b>.</p>  <h2>NOTES</h2>
<p>Do not pass an argument that produces a side effect, since it may be evaluated either once or twice.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
