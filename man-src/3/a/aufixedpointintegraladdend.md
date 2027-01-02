---
title: "AuFixedPointIntegralAddend(3)"
name: "aufixedpointintegraladdend"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufixedpointintegraladdend/"
description: "AuFixedPointIntegralAddend"
---

<h2><b>Name</b></h2>
<p><b>AuFixedPointIntegralAddend</b> - get the integer portion of a fixed point value.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuFixedPointIntegralAddend(fp)
AuFixedPoint fp;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>fp</i></dt> 
<dd>Specifies the fixed point value.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFixedPointIntegralAddend</b> returns the integral portion of the fixed point value.</p>
<p><b>AuFixedPointIntegralAddend</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFixePointFractionalAddend</b>, <b>AuFixePointFromFraction</b>, <b>AuFixePointFromSum</b>, <b>AuFixePointRoundDown</b>, <b>AuFixePointRoundUp</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
