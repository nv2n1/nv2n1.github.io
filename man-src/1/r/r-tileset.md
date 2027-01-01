---
title: "r.tileset(1)"
name: "r-tileset"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-tileset/"
description: "r.tileset – Produces tilings of the source projection for use in the destination region and projection."
---

<p><i></i><b>r.tileset</b> - Produces tilings of the source projection for use in the destination region and projection.</p> <h2>KEYWORDS</h2>
<p>raster, tiling</p> <h2>SYNOPSIS</h2>
<p>r.tileset r.tileset --help r.tileset [-gw] [region=string] sourceproj=string [sourcescale=string] [destproj=string] [destscale=string] [maxcols=integer] [maxrows=integer] [overlap=integer] [separator=character] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Produces shell script output</dd> 
<dt><b>-w</b></dt> 
<dd>Produces web map server query string output</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>region</b>=<i>string</i></dt> 
<dd>Name of region to use instead of current region for bounds and resolution</dd> 
<dt><b>sourceproj</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Source projection</dd> 
<dt><b>sourcescale</b>=<i>string</i></dt> 
<dd>Conversion factor from units to meters in source projection <br/> Default: <i>1</i></dd> 
<dt><b>destproj</b>=<i>string</i></dt> 
<dd>Destination projection, defaults to this location’s projection</dd> 
<dt><b>destscale</b>=<i>string</i></dt> 
<dd>Conversion factor from units to meters in source projection</dd> 
<dt><b>maxcols</b>=<i>integer</i></dt> 
<dd>Maximum number of columns for a tile in the source projection <br/> Default: <i>1024</i></dd> 
<dt><b>maxrows</b>=<i>integer</i></dt> 
<dd>Maximum number of rows for a tile in the source projection <br/> Default: <i>1024</i></dd> 
<dt><b>overlap</b>=<i>integer</i></dt> 
<dd>Number of cells tiles should overlap in each direction <br/> Default: <i>0</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Output field separator <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.tileset</i> generates sets of tiles in another projection that cover a region in this projection with adequate resolution. By default the current region and its resolution are used, the bounds and resolution of another region can be used via the region option.</p> <h2>NOTES</h2>
<p><i>r.tileset</i> does not make &quot;optimal&quot; tilings (as few tiles of the largest size less than the maximums). This means that from latitude longitude projection to an appropriate projection for a region, in the degenerate case, it may create tiles demanding up to twice the necessary information. Furthermore, generating a tiling near a divergant point of a source projection, such as the poles of a cylindrical source projections, results in divergence of the tile set.</p>
<p>Not generating &quot;optimal&quot; tilings may have another consequence; the aspect ratio of cells in the destination region will not necessarily carry over to the source region and generated tiles may have cells of strange aspect ratios. This might be a problem for some map request services presenting data in an inappropriate projection or with strict constraints on cell aspect ratio.</p> <h2>OUTPUT FORMAT</h2>
<p>Each tile is listed on a separate line in the output. The lines are formatted as follows: <br/>
</p>
<pre>5|125|45|175|80|100
</pre>
<p>This is the default output format. It is the tile’s minimum x coordinate, minimum y coordinate, maximum x coordinate, maximum y coordinate, width in cells, and height in cells separated by the &quot;|&quot; character. The fields can be separated by a different character by changing the fs option. <br/>
</p>
<pre>w=5;s=125;e=45;n=175;cols=80;rows=100;
</pre>
<p>This is output in a format convenient for setting variables in a shell script. <br/>
</p>
<pre>bbox=5,125,45,175&amp;width=80&amp;height=100
</pre>
<p>This is output in a format convenient for requesting data from some http services.</p> <h2>EXAMPLES</h2>
<p>Generates tiles in latitude longitude that cover the current region, each tile will be less than 1024 cells high and 2048 cells across. The bounds and sizes of tiles in the output are separated by | (pipe):</p>

<pre>r.tileset sourceproj=+init=epsg:4326 maxrows=1024 maxcols=2048
</pre><p>Generates tiles in latitude longitude projection that cover the named region &quot;ne-rio&quot;. The tiles will have 2 cells of overlap. The output format will be strings like the bbox requests for WMS servers:</p>
<pre>r.tileset sourceproj=+init=epsg:4326 overlap=2 -w region=ne-rio
</pre><p>Generates tiles in the coordinate reference system of the project &quot;IrishGrid&quot;. Each tile will be less than 300x400 cells in size, with 3 cells of overlap in the top and right sides of each tile. The output is in a format where each line is in shell script style. The substitution `g.proj -j project=IrishGrid` will only work in a unix style shell:</p>
<pre>r.tileset sourceproj=&quot;`g.proj -j project=IrishGrid`&quot; maxrows=400 maxcols=300 overlap=3 -g
</pre> <h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd><i>r.tileset</i> does not know about meridians that &quot;wrap-around&quot; in projections.</dd>
</dl> <h2>AUTHORS</h2>
<p>Cedric Shock <br/> Updated for GRASS 7 by Martin Landa, CTU in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: r.tileset source code (history)</p>
<p>Latest change: Thursday May 22 03:42:15 2025 in commit: 370bcb0490b421ac90b2dbe5766af9512cb08f92</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
