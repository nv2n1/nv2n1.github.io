---
title: "PS_setpolydash(3)"
name: "ps_setpolydash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_setpolydash/"
description: "PS_setpolydash – Sets appearance of a dashed line"
---

<p>PS_setpolydash – Sets appearance of a dashed line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_setpolydash(PSDoc *psdoc, float *arr, int length)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the length of the black and white portions of a dashed line. <b>arr</b> is a list of <b>length</b> 			elements alternately for the black and white portion.</p> <h2>SEE ALSO</h2>
<p>PS_setdash(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
