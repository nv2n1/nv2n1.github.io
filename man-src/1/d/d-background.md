---
title: "d.background(1)"
name: "d-background"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-background/"
description: "d.background – Fills the graphics display frame with user defined color."
---

<p><i></i><b>d.background</b> - Fills the graphics display frame with user defined color.</p> <h2>KEYWORDS</h2>
<p>display, graphics, background, fill, erase</p> <h2>SYNOPSIS</h2>
<p>d.background d.background --help d.background color=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>color</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Background color <br/> Either a standard color name or R:G:B triplet</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.background</i> will fill the image (or generally display monitor) with a single color specified by the <b>color</b> option.</p> <h2>NOTES</h2>
<p><i>d.background</i> is a frontend to <i>d.erase</i> and shares its limitations. Namely, it does not work with the wx monitors such as d.mon wx0.</p> <h2>EXAMPLES</h2>
<p>In this example, the <i>streets_wake</i> map from the North Carolina sample dataset is displayed with custom background color (specified using HTML hex color code) using <i>cairo</i> display monitor (creates file called <i>map.png</i>): <br/>
</p>
<pre>g.region vector=streets_wake
d.mon cairo
d.background color=#ADEFD1
d.vect map=streets_wake color=#00203F legend_label=&quot;Streets&quot;
d.legend.vect -b at=70,30 title=&quot;Wake County&quot;
</pre>
<p>Figure: Wake County street network with custom background color (North Carolina sample dataset)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.erase</i> <i></i></p> <h2>AUTHOR</h2>
<p>Vaclav Petras, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: d.background source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
