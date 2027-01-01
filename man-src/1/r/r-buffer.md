---
title: "r.buffer(1)"
name: "r-buffer"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-buffer/"
description: "r.buffer – Creates a raster map showing buffer zones surrounding cells that contain non-NULL category values."
---

<p><i></i><b>r.buffer</b> - Creates a raster map showing buffer zones surrounding cells that contain non-NULL category values.</p> <h2>KEYWORDS</h2>
<p>raster, buffer</p> <h2>SYNOPSIS</h2>
<p>r.buffer r.buffer --help r.buffer [-z] input=name output=name distances=float[,float,...] [units=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Ignore zero (0) data cells instead of NULL cells</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>distances</b>=<i>float[,</i><i>float</i>,...] <b>[required]</b></dt> 
<dd>Distance zone(s)</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units of distance <br/> Options: <i>meters, kilometers, feet, miles, nautmiles</i> <br/> Default: <i>meters</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.buffer</i> creates a new raster map showing buffer (a.k.a. &quot;distance&quot; or &quot;proximity&quot;) zones around all cells that contain non-NULL category values in an existing raster map. The distances of buffer zones from cells with non-zero category values are user-chosen and must be positive value(s). Suppose, for example, that you want to place buffer zones around roads. This program could create the raster map shown below on the right based on road information contained in the raster map shown on the left. <br/>
</p>
<pre>      000000000000000000000000 222233333333333333444444
      111000000000000000000000 111222222222223333333333
      000111111111100000000000 222111111111122223333333
      000000001000011100000000 332222221222211122222222
      000000001000000011111111 333333321233222211111111
      000000001000000000000000 433333321233333222222222
      000000001000000000000000 444443321233333333333333
      000000001000000000000000 444443321233443333333333
      000000001000000000000000 444443321233444444444444
      Category 0: No roads
      Category 1: Road location
      Category 2: Buffer Zone 1 around roads
      Category 3: Buffer Zone 2 around roads
      Category 4: Buffer Zone 3 around roads
</pre> <h2>NOTES</h2>
<p>The user has the option of identifying up to 250 continuous zones. The zones are identified by specifying the upper limit of each desired zone (<i>r.buffer</i> assumes that 0 is the starting point). &quot;Continuous&quot; is used in the sense that each category zone’s lower value is the previous zone’s upper value. The first buffer zone always has distance 0 as its lower bound. Buffer distances can be specified using one of five units with the <b>units</b> parameter.</p>
<p>Distances from cells containing the user-specified category values are calculated using the &quot;fromcell&quot; method. This method locates each cell that contains a category value from which distances are to be calculated, and draws the requested distance rings around them. This method works very fast when there are few cells containing the category values of interest, but works slowly when there are numerous cells containing the category values of interest spread throughout the area.</p>
<p><i>r.buffer</i> measures distances from center of cell to center of cell using Euclidean distance measure for planimetric coordinate reference systems (like UTM) and using ellipsoidal geodesic distance measure for latitude/longitude CRS.</p>
<p><i>r.buffer</i> calculates distance zones from all cells having non-NULL category values in the <b>input</b> map. If the user wishes to calculate distances from only selected <b>input</b> map category values, the user should run (for example) <i>r.reclass</i> prior to <i>r.buffer</i>, to reclass all categories from which distance zones are not desired to be calculated into category NULL.</p>
<p>The <b>-z</b> flag can be used to ignore raster values of zero instead of NULL values in the input raster map.</p>
<p>When working with massive raster regions consider the <i>r.buffer.lowmem</i> module if RAM use becomes a problem. The lowmem version can be &gt; 40x slower, but will work with minimal memory requirements. The classic <i>r.buffer</i> should be able to deal with raster maps of 32000x32000 size on a system with 1 GB RAM, and rasters of 90000x90000 on a system with 8 GB RAM without going into swap.</p> <h2>EXAMPLE</h2>
<p>In the following example (North Carolina sample dataset), the buffer zones would be (in the default map units of meters): 0-100, 101-200, 201-300, 301-400 and 401-500. <br/>
</p>
<pre>g.region raster=roadsmajor -p
r.buffer input=roadsmajor output=roadsmajor_buf distances=100,200,300,400,500
</pre>
<p>Result: <br/>
</p>
<pre>r.category input=roads.buf
      1       distances calculated from these locations
      2       0-100 meters
      3       100-200 meters
      4       200-300 meters
      5       300-400 meters
      6       400-500 meters
</pre><p><i>Distances to road</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.buffer.lowmem,</i> <i>r.grow,</i> <i>v.buffer</i> <i></i></p>
<p><i></i> <i>g.region,</i> <i>r.cost,</i> <i>r.distance,</i> <i>r.grow.distance,</i> <i>r.mapcalc,</i> <i>r.reclass</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.buffer source code (history)</p>
<p>Latest change: Wednesday Oct 15 09:22:00 2025 in commit: e64e7774967984ecd55169f76abdaac35de1ad21</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
