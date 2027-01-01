---
title: "r.out.xyz(1)"
name: "r-out-xyz"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-xyz/"
description: "r.out.xyz – Exports a raster map to a text file as x,y,z values based on cell centers."
---

<p><i></i><b>r.out.xyz</b> - Exports a raster map to a text file as x,y,z values based on cell centers.</p> <h2>KEYWORDS</h2>
<p>raster, export, output, ASCII, conversion</p> <h2>SYNOPSIS</h2>
<p>r.out.xyz r.out.xyz --help r.out.xyz [-i] input=name[,name,...] [output=name] [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Include no data values</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r.out.xyz</i> module exports a raster map as a list of x,y,z values into an ASCII text file.</p> <h2>NOTES</h2>
<p>This module will by default not export x,y coordinates for raster cells containing a NULL value. This includes cells masked by a raster mask. Using the flag <b>-i</b> also these raster cells will be included in the exported data.</p>
<p>This module, as all GRASS raster modules, will export cells based on the current region settings. See the <i>g.region</i> module for details.</p>
<p>The <i>r.out.ascii</i> module should be used to export an array (of size row x column) containing z values.</p>
<p><i>r.out.xyz</i> can combine several input raster maps, which can be convenient when it comes to e.g. produce ASCII point cloud files.</p>
<p><i>r.out.xyz</i> is simply a front-end to &quot;r.stats -1g[n]&quot;.</p> <h2>EXAMPLES</h2>
<p>In this example, a LiDAR elevation map in the North Carolina sample dataset is exported to CSV format. <br/>
</p>
<pre>g.region raster=elev_lid792_1m -p
r.out.xyz input=elev_lid792_1m output=elev_lid792_1m.csv separator=&quot;,&quot;
</pre>
<p>In this example, elevation data from the North Carolina dataset are exported along with R,G,B triplet of the related orthophoto into a combined file (requires the import of the supplementary high-resolution color orthophoto, here called &quot;ortho2010_t792&quot;): <br/>
</p>
<pre>g.region raster=elev_lid792_1m res=1 -a -p
r.out.xyz input=elev_lid792_1m,ortho2010_t792.red,ortho2010_t792.green,ortho2010_t792.blue \
        separator=space output=pointcloud.asc
# validate: X Y Z R G B
head -n 3 pointcloud.asc
638300.5 220749.5 126.338218689 78 84 71
638301.5 220749.5 126.3381958008 93 101 86
638302.5 220749.5 126.3414840698 68 77 59
</pre> <h2>TODO</h2>
<p>Implement this script as a <i>r.out.ascii</i> option?</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mask</i> <i>r.out.ascii,</i> <i>r.stats</i> <i></i></p> <h2>AUTHOR</h2>
<p>M. Hamish Bowman <br/> <i>Dept. Marine Science</i> <br/> Otago University, New Zealand</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.xyz source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
