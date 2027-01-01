---
title: "d.rast(1)"
name: "d-rast"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rast/"
description: "d.rast – Displays user-specified raster map in the active graphics frame."
---

<p><i></i><b>d.rast</b> - Displays user-specified raster map in the active graphics frame.</p> <h2>KEYWORDS</h2>
<p>display, graphics, raster</p> <h2>SYNOPSIS</h2>
<p>d.rast d.rast --help d.rast [-ni] map=name [values=value[-value][,value[-value],...]] [bgcolor=color] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Make null cells opaque</dd> 
<dt><b>-i</b></dt> 
<dd>Invert value list</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be displayed</dd> 
<dt><b>values</b>=<i>value[-value][,</i><i>value[-value]</i>,...]</dt> 
<dd>List of categories or values to be displayed</dd> 
<dt><b>bgcolor</b>=<i>color</i></dt> 
<dd>Background color (for null) <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>white</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.rast</i> displays the specified raster map in the active display frame on the graphics monitor.</p> <h2>EXAMPLE</h2>
<p>Display raster map &quot;elevation&quot;: <br/>
</p>
<pre>d.rast map=elevation
</pre><p><i>Figure: elevation raster map visualization</i> Display raster map &quot;elevation&quot; but only the raster cells with values between 75 and 80 meters: <br/>
</p>
<pre>d.rast map=elevation values=75-80
</pre><p><i>Figure: elevation raster map showing values between 75 and 80 meters</i> Display raster map &quot;landuse96_28m&quot; but only categories 1 and 2: <br/>
</p>
<pre>d.rast landuse96_28m values=1,2
</pre><p><i>Figure: landuse raster map showing categories 1 and 2</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rast.arrow,</i> <i>d.rast.num,</i> <i>d.rast.leg,</i> <i>d.legend,</i> <i>d.mon,</i> <i>d.erase,</i> <i>d.vect</i> <i></i></p>
<p><i></i> <i>wxGUI</i> <i></i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rast source code (history)</p>
<p>Latest change: Wednesday Feb 12 23:02:46 2025 in commit: 9c1146064f7c3c21fb0746063fa8bd2cdf4633cb</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
