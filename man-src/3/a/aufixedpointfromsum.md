---
title: "AuFixedPointFromSum(3)"
name: "aufixedpointfromsum"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufixedpointfromsum/"
description: "AuFixedPointFromSum"
---

<h2><b>Name</b></h2>
<p><b>AuFixedPointFromSum</b> - make a fixed point value</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuFixedPoint AuFixedPointFromSum(a, b)
int a;
int b;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>a</i></dt> 
<dd>Specifies the integral value for the fixed point value.</dd> 
<dt><i>b</i></dt> 
<dd>Specifies the fractional value for the fixed point value.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFixedPointFromSum</b> constructs a fixed point from the two arguments.</p>
<p><b>AuFixedPointFromSum</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFixePointFractionalAddend</b>, <b>AuFixePointFromFraction</b>, <b>AuFixePointIntegralAddend</b>, <b>AuFixePointRoundDown</b>, <b>AuFixePointRoundUp</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
