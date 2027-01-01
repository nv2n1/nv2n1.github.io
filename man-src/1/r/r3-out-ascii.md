---
title: "r3.out.ascii(1)"
name: "r3-out-ascii"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-out-ascii/"
description: "r3.out.ascii – Converts a 3D raster map layer into a ASCII text file."
---

<p><i></i><b>r3.out.ascii</b> - Converts a 3D raster map layer into a ASCII text file.</p> <h2>KEYWORDS</h2>
<p>raster3d, export, output, voxel, conversion, ASCII</p> <h2>SYNOPSIS</h2>
<p>r3.out.ascii r3.out.ascii --help r3.out.ascii [-hrdcm] input=string [output=name] [precision=integer] [null_value=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b></dt> 
<dd>Suppress printing of header information</dd> 
<dt><b>-r</b></dt> 
<dd>Switch the row order in output from north-&gt;south to south-&gt;north</dd> 
<dt><b>-d</b></dt> 
<dd>Switch the depth order in output from bottom-&gt;top to top-&gt;bottom</dd> 
<dt><b>-c</b></dt> 
<dd>Print grass6 compatible format. Flags -d and -r are ignored.</dd> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with input map</dd> 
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
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>3D raster map to be converted to ASCII</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for ASCII output file</dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of decimal places for floats <br/> Options: <i>0-20</i> <br/> Default: <i>8</i></dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.out.ascii</i> exports a 3D raster map in ASCII format. The <i>input</i> parameter is a valid 3D raster map in the current mapset search path. The <i>output</i> parameter is the name of an ASCII file which will be written in the current working directory.</p>
<p>If <i>output</i> is not specified then standard output (stdout) is used. The <i>-h</i> flag may be used to suppress header information. The module is sensitive to region settings (set with <i>g.region</i>).</p>
<p>The <i>-c</i> flag will create GRASS 6 <i>r3.in.ascii</i> compatible output.</p> <h2>NOTES</h2>
<p>The default format of the exported ASCII file is equivalent to that required by <i>r3.in.ascii</i>. In particular, files output by <i>r3.out.ascii</i> with header information may be converted back to 3D raster maps with <i>r3.in.ascii</i>.</p>
<p>The format of the ASCII file is: <br/>
</p>
<pre>version: <i>&quot;grass7&quot;</i>
order:   <i>&quot;nsbt&quot; or &quot;nstb&quot; or &quot;snbt&quot; or &quot;sntb&quot;</i>
north:   <i>floating point</i>
south:   <i>floating point</i>
east:    <i>floating point</i>
west:    <i>floating point</i>
top:     <i>floating point</i>
bottom:  <i>floating point</i>
rows:    <i>integer</i>
cols:    <i>integer</i>
levels:  <i>integer</i>
</pre><p>The <b>version</b> and <b>order</b> options have been introduced in GRASS 7 in June 2011. The <b>order</b> option describes the order of rows and depths in the output. It is possible to create output of different row order using the <i>-r</i> flag and output of different depths order using the <i>-d</i> flag. The default order is:</p>
<pre>west -&gt; east for columns
north -&gt; south for rows
bottom -&gt; top for depths
</pre>
<p>This header is followed by the cell values in <i>floating point</i> format organized in rows with constant <i>col</i> and <i>level</i> coordinate. The rows are organized by constant <i>level</i> coordinate. Individual cell values are separated by <i>space</i> or <i>CR</i>. Cell values are exported as a series of horizontal slices in row-major order. The data starts with the upper left corner (NW) at the bottom of the data set. The values at the following coordinates are exported: <br/>
</p>
<pre>(x, y + rows,     z) (x + 1, y + rows,     z) ... (x + cols, y + rows,     z)
(x, y + rows,     z) (x + 1, y + rows - 1, z) ... (x + cols, y + rows - 1, z)
          .                     .                                .
          .                     .                                .
          .                     .                                .
(x, y,   z + depths) (x + 1, y,   z + depths) ... (x + cols, y,   z + depths)
</pre><p>This order is compatible with the <i>r.in.ascii</i> row -&gt; column ordering.</p><p>Supported orders are:</p> <ul> <li><b>nsbt</b>: north -&gt; south and bottom -&gt; top ordering which is the default (no flags)</li> <li><b>snbt</b>: south -&gt; north and bottom -&gt; top ordering using <i>-r</i> flag</li> <li><b>nstb</b>: north -&gt; south and top -&gt; bottom ordering using <i>-d</i> flag</li> <li><b>sntb</b>: south -&gt; north and top -&gt; bottom ordering using <i>-rd</i> flag</li>
</ul> <p>The internal storage scheme of 3D raster maps is visualized in the following picture: <br/>
</p>
<table> <tr> <td><i>The coordinate system and tile layout of a voxel map in GRASS</i></td> </tr>
</table>
<p>One level maps can be imported with <i>r.in.ascii</i> (2D raster) using the default <b>nsbt</b> order and removing the header lines &quot;version&quot;, &quot;order&quot;, &quot;top&quot;, &quot;bottom&quot; and &quot;levels&quot;.</p> <h2>EXAMPLES</h2>
<p>We define a small region with 4 columns, 3 rows and 2 depths (4x3x2) and export it using different ordering definitions: <br/>
</p>
<pre>g.region res3=1 t=2 b=0 w=0 e=4 s=0 n=3
r3.mapcalc &quot;simple_example = row() + col() + depth()&quot;
</pre>
<p>Default order: <br/>
</p>
<pre>r3.out.ascii input=simple_example dp=0
version: grass7
order: nsbt
north: 3.000000
south: 0.000000
east: 4.000000
west: 0.000000
top: 2.000000
bottom: 0.000000
rows: 3
cols: 4
levels: 2
3 4 5 6
4 5 6 7
5 6 7 8
4 5 6 7
5 6 7 8
6 7 8 9
</pre>
<p>Inverse row order (-r) <br/>
</p>
<pre>r3.out.ascii input=simple_example dp=0 -r
version: grass7
order: snbt
north: 3.000000
south: 0.000000
east: 4.000000
west: 0.000000
top: 2.000000
bottom: 0.000000
rows: 3
cols: 4
levels: 2
5 6 7 8
4 5 6 7
3 4 5 6
6 7 8 9
5 6 7 8
4 5 6 7
</pre>
<p>Inverse depth order (-d) <br/>
</p>
<pre>r3.out.ascii input=simple_example dp=0 -d
version: grass7
order: nstb
north: 3.000000
south: 0.000000
east: 4.000000
west: 0.000000
top: 2.000000
bottom: 0.000000
rows: 3
cols: 4
levels: 2
4 5 6 7
5 6 7 8
6 7 8 9
3 4 5 6
4 5 6 7
5 6 7 8
</pre>
<p>Inverse row and depth order (-rd) <br/>
</p>
<pre>r3.out.ascii input=simple_example dp=0 -rd
version: grass7
order: sntb
north: 3.000000
south: 0.000000
east: 4.000000
west: 0.000000
top: 2.000000
bottom: 0.000000
rows: 3
cols: 4
levels: 2
6 7 8 9
5 6 7 8
4 5 6 7
5 6 7 8
4 5 6 7
3 4 5 6
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.in.ascii,</i> <i>r.out.ascii,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Roman Waupotitsch, Michael Shapiro, Helena Mitasova, Bill Brown, Lubos Mitas, Jaro Hofierka, Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.out.ascii source code (history)</p>
<p>Latest change: Wednesday Oct 01 19:33:56 2025 in commit: 2bff9b53785aeeed0248becad0089c3a0ec05479</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
