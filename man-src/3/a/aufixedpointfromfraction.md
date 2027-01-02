---
title: "AuFixedPointFromFraction(3)"
name: "aufixedpointfromfraction"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufixedpointfromfraction/"
description: "AuFixedPointFromFraction"
---

<h2><b>Name</b></h2>
<p><b>AuFixedPointFromFraction</b> - make a fixed point value.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuFixedPoint AuFixedPointFromFraction(nnn, ddd)
int nnn;
int ddd;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>nnn</i></dt> 
<dd>Specifies the numerator.</dd> 
<dt><i>ddd</i></dt> 
<dd>Specifies the denominator.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFixedPointFromFraction</b> constructs a fixed point value by dividing <i>nnn</i> by <i>ddd</i>.</p>
<p><b>AuFixedPointFromFraction</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFixePointFractionalAddend</b>, <b>AuFixePointFromSum</b>, <b>AuFixePointIntegralAddend</b>, <b>AuFixePointRoundDown</b>, <b>AuFixePointRoundUp</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
