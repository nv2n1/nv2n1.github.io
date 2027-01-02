---
title: "hime-tsin2gtab-phrase(1)"
name: "hime-tsin2gtab-phrase"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hime-tsin2gtab-phrase/"
description: "hime-tsa2d32, hime-tsd2a32, hime-tsd2a, hime-tsin2gtab-phrase – hime's Tsin tools"
---

<p>hime-tsa2d32, hime-tsd2a32, hime-tsd2a, hime-tsin2gtab-phrase – hime's Tsin tools</p> <h2>SYNOPSIS</h2>
<pre><code>hime-tsa2d32
hime-tsd2a32 [-nousecount]
hime-tsd2a [-nousecount]
hime-tsin2gtab-phrase src.gtab outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hime-tsa2d32</b> is a tool to import Tsin input method phrase database.</p>
<p><b>hime-tsd2a32</b> is a tool to export Tsin input method phrase database.</p>
<p><b>hime-tsd2a</b> is an old tool only for back-compatibility. <b>hime-tsin2gtab-phrase</b> is a tool to extract phrases from gtab file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nousecount</b></dt> 
<dd>Do not record usecount when exporting phrase database of Tsin input method.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>HIME_NO_RELOAD</dt> 
<dd>Tell hime server do not reload data after execution of hime-tsa2d32.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hime</b>(1), <b>hime-tslearn.</b></p> <h2>AUTHOR</h2>
<p>hime-tsa2d32, hime-tsd2a32, hime-tsd2a and hime-tsin2gtab-phrase were written by Edward Der-Hua Liu &lt;cp76@csie.nctu.edu.tw&gt;.</p>
