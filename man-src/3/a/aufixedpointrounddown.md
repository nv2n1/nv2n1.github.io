---
title: "AuFixedPointRoundDown(3)"
name: "aufixedpointrounddown"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufixedpointrounddown/"
description: "AuFixedPointRoundDown"
---

<h2><b>Name</b></h2>
<p><b>AuFixedPointRoundDown</b> - get the rounded down integer portion of a fixed point value.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuFixedPointRoundDown(fp)
AuFixedPoint fp;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>fp</i></dt> 
<dd>Specifies the fixed point to round down.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFixedPointRoundDown</b> returns the rounded down integer portion of <b>fp</b>.</p>
<p><b>AuFixedPointRoundDown</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFixePointFractionalAddend</b>, <b>AuFixePointFromFraction</b>, <b>AuFixePointFromSum</b>, <b>AuFixePointIntegralAddend</b>, <b>AuFixePointRoundUp</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
