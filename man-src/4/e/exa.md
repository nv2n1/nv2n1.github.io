---
title: "exa(4)"
name: "exa"
section: "4"
letter: "e"
url: "/docs/linux/man/4-exa/"
description: "exa – new 2D acceleration architecture for X.Org"
---

<p>exa – new 2D acceleration architecture for X.Org</p> <h2>DESCRIPTION</h2>
<p><b>EXA</b> provides a simple API for video drivers to implement for 2D acceleration. It is a module loaded by drivers, and is not intended to be loaded on its own. See your driver's manual page for how to enable <b>EXA</b>.</p>
<p>The <b>EXA</b> architecture is designed to make accelerating the Render extension simple and efficient, and results in various performance tradeoffs compared to XAA. Some xorg.conf options are available for debugging performance issues or driver rendering problems. They are not intended for general use.</p>
<dl> 
<dt><b>Option &quot;EXANoComposite&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Disables acceleration of the Composite operation, which is at the heart of the Render extension. Not related to the Composite extension. Default: No.</dd> 
<dt><b>Option &quot;EXANoUploadToScreen&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Disables acceleration of uploading pixmap data to the framebuffer. Default: No.</dd> 
<dt><b>Option &quot;EXANoDownloadFromScreen&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Disables acceleration of downloading of pixmap data from the framebuffer. <b>NOTE:</b> Not usable with drivers which rely on DownloadFromScreen succeeding. Default: No.</dd> 
<dt><b>Option &quot;MigrationHeuristic&quot; &quot;</b><i>anystr</i><b>&quot;</b></dt> 
<dd>Chooses an alternate pixmap migration heuristic, for debugging purposes. The default is intended to be the best performing one for general use, though others may help with specific use cases. Available options include &quot;always&quot;, &quot;greedy&quot;, and &quot;smart&quot;. Default: always.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5).</b></p> <h2>AUTHORS</h2>
<p>Authors include: Keith Packard, Eric Anholt, Zack Rusin, and Michel Dänzer</p>
