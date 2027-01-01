---
title: "r.mask(1)"
name: "r-mask"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-mask/"
description: "r.mask – Creates a raster mask for limiting raster operation."
---

<p><i></i><b>r.mask</b> - Creates a raster mask for limiting raster operation.</p> <h2>KEYWORDS</h2>
<p>raster, mask, null data, no-data</p> <h2>SYNOPSIS</h2>
<p>r.mask r.mask --help r.mask [-ir] [raster=name] [maskcats=string] [vector=name] [layer=string] [cats=range] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Create inverse mask</dd> 
<dt><b>-r</b></dt> 
<dd>Remove existing mask (overrides other options)</dd> 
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
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Name of raster map to use as mask</dd> 
<dt><b>maskcats</b>=<i>string</i></dt> 
<dd>Raster values to use for mask <br/> Format: 1 2 3 thru 7 * <br/> Default: <i>*</i></dd> 
<dt><b>vector</b>=<i>name</i></dt> 
<dd>Name of vector map to use as mask <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (vector) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values (vector) <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword (vector) <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.mask</i> facilitates the creation and management of a raster mask to control raster operations. While the computational region specifies the extent (rectangular bounding box) and resolution, the mask specifies the area that should be considered for the operations and area which should be ignored. The mask is represented as a raster map called MASK by default.</p>
<p>The mask is applied when <i>reading</i> an existing GRASS raster map, for example when used as an input map in a module. The mask will block out certain areas of a raster map from analysis and/or display, by &quot;hiding&quot; them from sight of other GRASS modules. Data falling within the boundaries of the mask can be modified and operated upon by other GRASS raster modules; data falling outside the mask is treated as if it were NULL.</p>
<p>By default, <i>r.mask</i> converts any non-NULL value in the input map, including zero, to 1. All these areas will be part of the mask (see the notes for more details). To only convert specific values (or range of values) to 1 and the rest to NULL, use the <i>maskcats</i> parameter.</p>
<p>Because the mask raster map created with <i>r.mask</i> is actually only a reclass map named MASK by default, it can be copied, renamed, removed, and used in analyses, just like other GRASS raster maps.</p>
<p>The user should be aware that a mask remains in place until it is removed or renamed. To remove a mask and restore raster operations to normal (i.e., all cells of the current region), remove the mask by setting the <b>-r</b> flag (r.mask -r). Alternatively, a mask can be removed using <i>g.remove</i> or by renaming it to any other name with <i>g.rename</i>.</p>
<p>The GRASS_MASK environment variable can be used to specify the raster map which will be used as a mask. If the environment variable is not defined, the name MASK is used instead.</p> <h2>NOTES</h2>
<p>The above method for specifying a &quot;mask&quot; may seem counterintuitive. Areas inside the mask are not hidden; areas outside the mask will be ignored until the mask is removed.</p>
<p><i>r.mask</i> uses <i>r.reclass</i> to create a reclassification of an existing raster map and names it MASK by default. A reclass map takes up less space, but is affected by any changes to the underlying map from which it was created. The user can select category values from the input raster to use in the mask with the <i>maskcats</i> parameter; if <i>r.mask</i> is run from the command line, the category values listed in <i>maskcats</i> must be quoted (see example below). Note that the <i>maskcats</i> can only be used if the input map is an integer map.</p> <h3>Different ways to create a mask</h3>
<p>Mask can be created using <i>r.mask</i> or by creating a mask raster map directly.</p>
<p>The <i>r.mask</i> tool creates a mask with values 1 and NULL. By default, <i>r.mask</i> converts all non-NULL cells to 1. If a raster with ones (1) and NULLs values is used with <i>r.mask</i>, all raster cells with value 1 will be included in the computation, while those with NULL will be masked out. <br/>
</p>
<pre>r.mapcalc -s &quot;map1 = if(row() &lt; col(), 1, null())&quot;
r.mask raster=map1
</pre><p>If a binary map with zeros and ones as values is used with <i>r.mask</i>, and both NULLs and zeros should be masked out, the <b>maskcats</b> parameter can be used to specify the values that should be masked out:
</p><pre>r.mapcalc -s &quot;map2 = if(row() &lt; col(), 1, 0)&quot;
r.mask raster=map2 maskcats=&quot;0&quot;
</pre>
<p>Mask can also be created directly using any tools that have a raster as output, by naming the output raster MASK (or whatever the GRASS_MASK environment variable is set to). Both NULLs and zeros will be masked out in the raster mask. This allows for creation of a simple binary raster with only ones and zeros where cells with zeros in the mask raster are excluded from the computation (behaving as if they were NULL). A raster with zeros and ones can be created and used directly as a mask by naming the output raster MASK, e.g., using raster algebra: <br/>
</p>
<pre>r.mapcalc -s &quot;MASK = if(row() &lt; col(), 1, 0)&quot;
</pre> <h3>Handling of floating-point maps</h3>
<p><i>r.mask</i> treats floating-point maps the same as integer maps (except that floating maps are not allowed in combination with the <i>maskcats</i> parameter); all non-NULL values of the input raster map are converted to 1 and are thus part of the mask. In the example below, all raster cells are part of the mask, i.e., nothing is blocked out from analysis and/or display. <br/>
</p>
<pre>r.mapcalc &quot;map3 = rand(0.0,1.0)&quot;
r.mask raster=map3
</pre>
<p>However, when using another method than <i>r.mask</i> to create a mask, the user should be aware that the mask is read as an integer map. If mask is a floating-point map, the values will be converted to integers using the map’s quantisation rules (this defaults to round-to-nearest, but can be changed with r.quant). <br/>
</p>
<pre>r.mapcalc &quot;map4 = rand(0.0,1.0)&quot;
g.copy raster=map4,MASK
</pre>
<p>In the example above, raster cells with a rounded value of 1 are part of the mask, while raster cells with a rounded value of 0 are converted to NULL and consequently blocked out from analysis and/or display.</p> <h2>EXAMPLES</h2>
<p>The examples are based on the North Carolina sample dataset.</p>
<p>Create a raster mask, for constraining the calculation of univariate statistics of the elevation values for &quot;lakes&quot;: <br/>
</p>
<pre># set computation region to lakes raster map
g.region raster=lakes -p
# use lakes as mask
r.mask raster=lakes
# get statistics for elevation pixels of lakes:
r.univar elevation
</pre><p>Remove the raster mask with the -r flag:
</p><pre>r.mask -r
</pre><p>Creating a mask from selected categories in the North Carolina ’geology_30m’ raster map:
</p><pre>g.region raster=geology_30m -p
r.category geology_30m
d.mon wx0
d.rast geology_30m
r.mask raster=geology_30m maskcats=&quot;217 thru 720&quot;
d.mon wx0
d.rast geology_30m
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mapcalc,</i> <i>r.reclass,</i> <i>g.remove,</i> <i>g.rename,</i> <i>r.quant</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Barton, Arizona State University</p> <h2>SOURCE CODE</h2>
<p>Available at: r.mask source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
