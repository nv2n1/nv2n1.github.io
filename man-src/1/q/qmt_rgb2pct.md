---
title: "qmt_rgb2pct(1)"
name: "qmt_rgb2pct"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmt_rgb2pct/"
description: "qmt_rgb2pct – a rgb2pct replacement that does not need python"
---

<p>qmt_rgb2pct – a rgb2pct replacement that does not need python</p>
 <h2>SYNOPSIS</h2>
<pre><code>qmt_rgb2pct [ -v | --version ] [ -h | --help ] [ -n | --ncolors &lt;number&gt;] [ -p | --pct &lt;filename&gt;] [ -s | --sct &lt;filename&gt;] source traget</code></pre><h2>DESCRIPTION</h2>
<p>Convert GeoTiff files with RGB or RGBA color scheme into a dithered GeoTiff with color table</p>
<p>Main features: <br/> - Optional read external color table <br/> - Optional save external color table	 <br/> - Convert aplha band into a no data value	</p>
 <h2>OPTIONS</h2>
<p><b>-h, --help</b> <br/> Displays this help.</p>
<p><b>-v, --version </b> <br/> Displays version information. <br/> <br/> <b>-n, --ncolors &lt;number&gt; </b> <br/> Number of colors. (default: 255) <br/> <br/> <b>-p, --pct &lt;filename&gt; </b> <br/> Input palette file for color table (*.vrt) <br/> <br/> <b>-s, --sct &lt;filename&gt; </b> <br/> Save color table to palette file (*.vrt)</p>
<p><b>source </b> <br/> Source file. <br/> <br/> <b>target </b> <br/> Target file.</p> <h2>SEE ALSO</h2>
<p>https://github.com/Maproom/qmapshack/wiki/DocMain</p>
 <h2>AUTHOR</h2>
<p>qmt_rgb2pct was written and is currently maintained by Oliver Eichler <b>&lt;oliver.eichler@gmx.de&gt;</b>.</p>
