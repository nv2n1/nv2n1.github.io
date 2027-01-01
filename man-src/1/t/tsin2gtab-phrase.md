---
title: "tsin2gtab-phrase(1)"
name: "tsin2gtab-phrase"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsin2gtab-phrase/"
description: "tsa2d32, tsd2a32, tsd2a, tsin2gtab-phrase – gcin's Tsin tools"
---

<p>tsa2d32, tsd2a32, tsd2a, tsin2gtab-phrase – gcin's Tsin tools</p> <h2>SYNOPSIS</h2>
<pre><code>tsa2d32
tsd2a32 [-nousecount]
tsd2a [-nousecount]
tsin2gtab-phrase src.gtab outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>tsa2d32</b> is a tool to import Tsin input method phrase database.</p>
<p><b>tsd2a32</b> is a tool to export Tsin input method phrase database.</p>
<p><b>tsd2a</b> is an old tool only for back-compatibility. <b>tsin2gtab-phrase</b> is a tool to extract phrases from gtab file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nousecount</b></dt> 
<dd>Do not record usecount when exporting phrase database of Tsin input method.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>GCIN_NO_RELOAD</dt> 
<dd>Tell gcin server do not reload data after execution of tsa2d32.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcin/">gcin</a></b>(1), <b>tslearn.</b></p> <h2>AUTHOR</h2>
<p>tsa2d32, tsd2a32, tsd2a and tsin2gtab-phrase were written by Edward Der-Hua Liu &lt;cp76@csie.nctu.edu.tw&gt;.</p>
