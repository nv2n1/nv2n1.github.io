---
title: "xmgetcolorcalculation(3)"
name: "xmgetcolorcalculation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetcolorcalculation/"
description: "XmGetColorCalculation – A function to get the procedure used for default color calculation \"XmGetColorCalculation\" \"Color functions\" \"XmGetColorCalculation\""
---

<p><b>XmGetColorCalculation</b> – A function to get the procedure used for default color calculation &quot;XmGetColorCalculation&quot; &quot;Color functions&quot; &quot;XmGetColorCalculation&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmColorProc XmGetColorCalculation(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetColorCalculation</b> returns the procedure being used to calculate default colors.</p>
<p>For a description of <b>XmColorProc</b>, see <b><a href="/docs/linux/man/3-xmsetcolorcalculation/">XmSetColorCalculation</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the procedure used for default color calculation.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmchangecolor/">XmChangeColor</a></b>(3), <b><a href="/docs/linux/man/3-xmgetcolors/">XmGetColors</a></b>(3), and <b><a href="/docs/linux/man/3-xmsetcolorcalculation/">XmSetColorCalculation</a></b>(3).</p>
