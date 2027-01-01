---
title: "r.patch(1)"
name: "r-patch"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-patch/"
description: "r.patch – Creates a composite raster map layer by using known category values from one (or more) map layer(s) to fill in areas of \"no data\" in another map layer."
---

<p><i></i><b>r.patch</b> - Creates a composite raster map layer by using known category values from one (or more) map layer(s) to fill in areas of &quot;no data&quot; in another map layer.</p> <h2>KEYWORDS</h2>
<p>raster, geometry, mosaicking, merge, patching, aggregation, series, parallel</p> <h2>SYNOPSIS</h2>
<p>r.patch r.patch --help r.patch [-zs] input=name[,name,...] output=name [nprocs=integer] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Use zero (0) for transparency instead of NULL</dd> 
<dt><b>-s</b></dt> 
<dd>Do not create color and category files</dd> 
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
<dd>Name of raster maps to be patched together</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for resultant raster map</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The GRASS program <i>r.patch</i> allows the user to build a new raster map the size and resolution of the current region by assigning known data values from input raster maps to the cells in this region. <br/> In case of overlapping input raster maps this is done by filling in &quot;no data&quot; cells, those that do not yet contain data, contain NULL data, or, optionally contain 0 data, with the data from the first input map. Once this is done the remaining holes are filled in by the next input map, and so on. <br/> In case of adjacent input raster maps the output map contains the map mosaic.</p>
<p>Hence this command is useful for</p> <ul> <li>making a composite raster map layer from two or more adjacent map layers,</li> <li>for filling in &quot;holes&quot; in a raster map layer’s data (e.g., in digital elevation data), or</li> <li>for updating an older map layer with more recent data.</li>
</ul><p>The current geographic region definition and mask settings are respected.</p><p><i>Figure: Result of patching of two raster maps containing NULLs</i> <i>using the default settings.</i></p> <h3>Stacking order</h3>
<p>The first <i>name</i> listed in the string <b>input=</b><i>name</i>,<i>name</i>,<i>name</i>,... is the name of the first map whose data values will be used to fill in cells in the current region. Then, the second through the last input maps (..., <i>name</i>, <i>name</i>, ...) will be used, in order, to supply data values for the remaining &quot;no data&quot; cells (or cells with value 0 with <b>-z</b> flag).</p>
<p>In other words, the first raster map is used first and if it had some &quot;no data&quot; cells, then second raster map is used for these cells, then the third and so on. So the formal command line syntax can be also written as <b>input=</b><i>primary</i>,<i>secondary</i>,<i>tertiary</i>,... For two raster maps, the first one can be viewed as the primary one or the default one and the second one as the secondary one or a fallback.</p>
<p><i>Figure: Result of patching of two raster maps using the</i> <i></i><b>-z</b> flag to treat zeros as NULLs. Note the value 1 being preserved from the first raster while the value 6 is taken from the second raster instead of the value 0 from the first raster because zeros are replaced with the <b>-z</b> flag active.</p> <h3>Relation to SQL COALESCE() function</h3>
<p>The module is corresponds to the SQL COALESCE() function. This function takes two or more arguments and returns a copy of its first non-NULL argument. If all arguments are NULL, the function returns NULL.</p>
<p>The <i>r.patch</i> module iterates over all cells and for each cell of the output raster map uses the first corresponding non-NULL cell in the series of the input raster maps.</p> <h3>Example of filling areas</h3>
<p>Below, the raster map layer on the far left is <b>patched</b> with the middle (<i>patching</i>) raster map layer, to produce the <i>composite</i> raster map layer on the right. The example assumes zero values to be treated as NULLs (<b>-z</b> flag). <br/>
</p>
<pre>  1 1 1 0 2 2 0 0    0 0 1 1 0 0 0 0    1 1 1 1 2 2 0 0
  1 1 0 2 2 2 0 0    0 0 1 1 0 0 0 0    1 1 1 2 2 2 0 0
  3 3 3 3 2 2 0 0    0 0 0 0 0 0 0 0    3 3 3 3 2 2 0 0
  3 3 3 3 0 0 0 0    4 4 4 4 4 4 4 4    3 3 3 3 4 4 4 4
  3 3 3 0 0 0 0 0    4 4 4 4 4 4 4 4    3 3 3 4 4 4 4 4
  0 0 0 0 0 0 0 0    4 4 4 4 4 4 4 4    4 4 4 4 4 4 4 4
</pre>
<p>Switching the <i>patched</i> and the <i>patching</i> raster map layers produces the following results: <br/>
</p>
<pre>  0 0 1 1 0 0 0 0    1 1 1 0 2 2 0 0    1 1 1 1 2 2 0 0
  0 0 1 1 0 0 0 0    1 1 0 2 2 2 0 0    1 1 1 1 2 2 0 0
  0 0 0 0 0 0 0 0    3 3 3 3 2 2 0 0    3 3 3 3 2 2 0 0
  4 4 4 4 4 4 4 4    3 3 3 3 0 0 0 0    4 4 4 4 4 4 4 4
  4 4 4 4 4 4 4 4    3 3 3 0 0 0 0 0    4 4 4 4 4 4 4 4
  4 4 4 4 4 4 4 4    0 0 0 0 0 0 0 0    4 4 4 4 4 4 4 4
</pre> <h2>NOTES</h2>
<p>Frequently, this program is used to patch together adjacent map layers which have been digitized separately. The program <i>v.mkgrid</i> can be used to make adjacent maps align neatly.</p>
<p>The user should check the current geographic region settings before running <i>r.patch</i>, to ensure that the region boundaries encompass all of the data desired to be included in the composite map and to ensure that the region resolution is the resolution of the desired data. To set the geographic region settings to one or several raster maps, the <i>g.region</i> program can be used: <br/>
</p>
<pre>g.region raster=map1[,map2[,...]]
</pre>
<p>Use of <i>r.patch</i> is generally followed by use of the GRASS programs <i>g.remove</i> and <i>g.rename</i>; <i>g.remove</i> is used to remove the original (un-patched) raster map layers, while <i>g.rename</i> is used to then assign to the newly-created composite (patched) raster map layer the name of the original raster map layer.</p>
<p><i>r.patch</i> reads the existing category label files and color tables from the <i>input</i> maps and creates these files for the patched, composite <i>output</i> map. This can be quite time consuming for certain maps, especially if there are many different category values across the patched maps. The <i>-s</i> flag allows disabling the reading and creation of these support files, meaning that the <i>output</i> map will have no category labels and no explicit color table.</p>
<p>Number of raster maps to be processed is given by the limit of the operating system. For example, both the hard and soft limits are typically 1024. The soft limit can be changed with e.g. ulimit -n 1500 (UNIX-based operating systems) but not higher than the hard limit. If it is too low, you can as superuser add an entry in <br/>
</p>
<pre>/etc/security/limits.conf
# &lt;domain&gt;      &lt;type&gt;  &lt;item&gt;         &lt;value&gt;
your_username  hard    nofile          1500
</pre><p>This would raise the hard limit to 1500 file. Be warned that more files open need more RAM. See also the Wiki page Hints for large raster data processing.</p><p>Operating systems usually limit the length of the command line which limits the number of input raster maps user can pass to the module using the option <b>input</b>. In that case, <i>r.series</i> can be used instead of <i>r.patch</i>.</p> <h3>PERFORMANCE</h3>
<p>By specifying the number of parallel processes with <b>nprocs</b> option, <i>r.patch</i> can run significantly faster, see benchmarks below. <br/> <i>Figure: Benchmark on the left shows execution time for different</i> <i>number of cells, benchmark on the right shows execution time</i> <i>for different memory size for 5000x5000 raster. See benchmark scripts in source code.</i> <i>(Intel Core i9-10940X CPU @ 3.30GHz x 28) </i></p>
<p>To reduce the memory requirements to minimum, set option <b>memory</b> to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.</p> <h2>EXAMPLES</h2> <h3>Example with three maps</h3>
<p>The input are three maps called roads, water and forest. Primarily, we want to use the values from roads, then from water and if no other values are available we want to use forest. First we set the computation region assuming that the all three maps fully overlap and have the same resolution (so we can safely use the just the one without further modifications of the region). Then we perform the patching. <br/>
</p>
<pre>g.region raster=roads
r.patch input=roads,water,forest output=result
</pre> <h3>Map mosaic example using Bash syntax</h3>
<p>Create a list of maps matching a pattern, extend the region to include them all, and patch them together to create a mosaic. Overlapping maps will be used in the order listed. <br/>
</p>
<pre>MAPS=`g.list type=raster separator=comma pat=&quot;map_*&quot;`
g.region raster=$MAPS -p
r.patch input=$MAPS output=maps_mosaic
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>g.remove,</i> <i>g.rename,</i> <i>r.mapcalc,</i> <i>r.support,</i> <i>r.series,</i> <i>v.mkgrid</i> <i></i></p>
<p>Hints for large raster data processing</p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Huidae Cho (-z flag and performance improvement) <br/> Aaron Saw Min Sern (OpenMP support).</p> <h2>SOURCE CODE</h2>
<p>Available at: r.patch source code (history)</p>
<p>Latest change: Sunday Jul 27 05:53:30 2025 in commit: da409580ef15011f3bac379c76d41101c9e36347</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
