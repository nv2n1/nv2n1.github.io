---
title: "PS_setmiterlimit(3)"
name: "ps_setmiterlimit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_setmiterlimit/"
description: "PS_setmiterlimit – Sets the miter limit"
---

<p>PS_setmiterlimit – Sets the miter limit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_setmiterlimit(PSDoc *psdoc, float value)</code></pre><h2>DESCRIPTION</h2>
<p>If two lines join in a small angle and the line join is set to miter, then the resulting spike will be very long. The miter limit is the maximum ratio of the miter length (the length of the spike) and the line width.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
