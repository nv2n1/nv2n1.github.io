---
title: "AuFixedPointFractionalAddend(3)"
name: "aufixedpointfractionaladdend"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufixedpointfractionaladdend/"
description: "AuFixedPointFractionalAddend"
---

<h2><b>Name</b></h2>
<p><b>AuFixedPointFractionalAddend</b> -</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuFixedPointFractionalAddend(fp)
AuFixedPoint fp;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>fp</i></dt> 
<dd>Specifies the fixed point value.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFixedPointFractionalAddend</b> returns the integer portion of <i>fp</i>.</p>
<p><b>AuFixedPointFractionalAddend</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFixePointFromFraction</b>, <b>AuFixePointFromSum</b>, <b>AuFixePointIntegralAddend</b>, <b>AuFixePointRoundDown</b>, <b>AuFixePointRoundUp</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
