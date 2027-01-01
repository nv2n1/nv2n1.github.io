---
title: "r3.in.ascii(1)"
name: "r3-in-ascii"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-in-ascii/"
description: "r3.in.ascii – Converts a 3D ASCII raster text file into a (binary) 3D raster map."
---

<p><i></i><b>r3.in.ascii</b> - Converts a 3D ASCII raster text file into a (binary) 3D raster map.</p> <h2>KEYWORDS</h2>
<p>raster3d, import, voxel, conversion, ASCII</p> <h2>SYNOPSIS</h2>
<p>r3.in.ascii r3.in.ascii --help r3.in.ascii input=name output=name [null_value=string] [type=string] [precision=string] [compression=string] [tiledimension=XxYxZ] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input file to be imported <br/> ’-’ for standard input</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value data cell (use ’none’ if no such value) <br/> Default: <i>*</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Data type used in the output raster3d map <br/> Options: <i>default, double, float</i> <br/> Default: <i>default</i></dd> 
<dt><b>precision</b>=<i>string</i></dt> 
<dd>Number of digits used as mantissa in the internal map storage, 0 -23 for float, 0 - 52 for double, max or default <br/> Default: <i>default</i></dd> 
<dt><b>compression</b>=<i>string</i></dt> 
<dd>The compression method used in the output raster3d map <br/> Options: <i>default, zip, none</i> <br/> Default: <i>default</i></dd> 
<dt><b>tiledimension</b>=<i>XxYxZ</i></dt> 
<dd>The dimensions of the tiles used in the output raster3d map (XxYxZ or default: 16x16x8) <br/> Default: <i>default</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.in.ascii</i> allows a user to create a (binary) GRASS 3D raster map layer from a 3D ASCII raster input file.</p>
<p>The <i>tiledimension</i> parameter defines the dimension of the tiles used in the output file. The format is: XxYxZ</p>
<p>The <i>nv</i> parameter specifies which value to convert to NULL-value. If the specified value is <i>none</i>, no conversion is performed. Default is <i>none</i>.</p> <h2>NOTES</h2>
<p>The data is automatically imported into the correct internal coordinate system, that is visualized in the following picture, independently from the specified ordering in the ASCII input file: <br/>
</p>
<table> <tr> <td><i>The volume coordinate system and tile layout of the imported voxel map</i></td> </tr>
</table> <h3>Format</h3>
<p>The format of the 3D ASCII file: <br/>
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
</pre>
<p>The version and order option have been introduced in GRASS 7 in June 2011. The version option is self explaining. The order option specifies the row and depth order of the data in the input file. The supported row/depth ordering is documented in the <i>r3.out.ascii</i> manual page. The order of the data in the input file does not specify the data order in the generated output 3D raster map which is in any case <i>north -&gt; south, west -&gt; east, bottom -&gt; top</i> order. So dependent on the order information the data is automatically imported into the correct internal coordinate system.</p>
<p>The version and order options are not mandatory. In case no version and order option is specified, the default GRASS 6 ASCII format is assumed.</p>
<p>This header is followed by the cell values in <i>floating point</i> format organized in rows with constant <i>col</i> and <i>level</i> coordinate. The rows are organized by constant <i>level</i> coordinate. Individual cell values are separated by <i>space</i> or <i>CR</i>.</p> <h2>EXAMPLES</h2>
<p>4x3x2 sample. Note in case no specific ordering is specified in the input file the upper-left (NW) corner of the bottom level comes first. The according order option is: nsbt for north -&gt; south, bottom -&gt; top ordering. This is identical with <i>r.in.ascii</i> for single level data. So the y coordinate is 0 at the northern edge. north: 3.0 <br/> south: 0.0 <br/> east: 4.0 <br/> west: 0.0 <br/> top: 2.0 <br/> bottom: 0.0 <br/> rows: 3 <br/> cols: 4 <br/> levels: 2 <br/> w111x1,y1,z1 w211x2,y1,z1 w311x3,y1,z1 w411x4,y1,z1 <br/> w121x1,y2,z1 w221x2,y2,z1 w321x3,y2,z1 w421x4,y2,z1 <br/> w131x1,y3,z1 w231x2,y3,z1 w331x3,y3,z1 w431x4,y3,z1 <br/> w112x1,y1,z2 w212x2,y1,z2 w312x3,y1,z2 w412x4,y1,z2 <br/> w122x1,y2,z2 w222x2,y2,z2 w322x3,y2,z2 w422x4,y2,z2 <br/> w132x1,y3,z2 w232x2,y3,z2 w332x3,y3,z2 w432x4,y3,z2 <br/>
</p>
<p>Note that unit tests for <i>r3.in.ascii</i> are implemented in the <i>test.r3.out.ascii.sh</i> script located in the <i>r3.out.ascii</i> directory.</p> <h2>EXAMPLES</h2>
<p>Please refer to the detailed examples in r3.out.ascii.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.ascii,</i> <i>r3.out.ascii,</i> <i>v.to.rast3,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Roman Waupotitsch, Michael Shapiro, Helena Mitasova, Bill Brown, Lubos Mitas, Jaro Hofierka, Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.in.ascii source code (history)</p>
<p>Latest change: Tuesday Feb 18 17:20:26 2025 in commit: 688e625e7db3be9a465ce99ba25f36d2ebdd5aeb</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
