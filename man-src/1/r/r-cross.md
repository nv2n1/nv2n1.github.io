---
title: "r.cross(1)"
name: "r-cross"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-cross/"
description: "r.cross – Creates a cross product of the category values from multiple raster map layers."
---

<p><i></i><b>r.cross</b> - Creates a cross product of the category values from multiple raster map layers.</p> <h2>KEYWORDS</h2>
<p>raster, statistics</p> <h2>SYNOPSIS</h2>
<p>r.cross r.cross --help r.cross [-z] input=string[,string,...] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Non-NULL data only</dd> 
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
<dt><b>input</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Names of 2-30 input raster maps</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.cross</i> creates an <i>output</i> raster map layer representing all unique combinations of category values in the raster input layers (<b>input=</b><i>name,name,name</i>, ...). At least two, but not more than 30, <i>input</i> map layers must be specified. The user must also specify a name to be assigned to the <i>output</i> raster map layer created by <i>r.cross</i>.</p> <h2>OPTIONS</h2>
<p>With the <b>-z</b> flag NULL values are not crossed. This means that if a NULL value occurs in any input data layer, this combination is ignored, even if other data layers contain non-NULL data. In the example given below, use of the <b>-z</b> option would cause 3 categories to be generated instead of 5.</p>
<p>If the <b>-z</b> flag is not specified, then map layer combinations in which some values are NULL will be assigned a unique category value in the resulting output map.</p>
<p>Category values in the new <i>output</i> map layer will be the cross-product of the category values from these existing <i>input</i> map layers.</p> <h2>EXAMPLE</h2>
<p>For example, suppose that, using two raster map layers, the following combinations occur: <br/>
</p>
<pre>          map1   map2
          ___________
          NULL    1
          NULL    2
           1      1
           1      2
           2      4
</pre>
<p><i>r.cross</i> would produce a new raster map layer with 5 categories: <br/>
</p>
<pre>          map1   map2   output
          ____________________
          NULL    1       0
          NULL    2       1
           1      1       2
           1      2       3
           2      4       4
</pre>
<p>Note: The actual category value assigned to a particular combination in the <i>result</i> map layer is dependent on the order in which the combinations occur in the input map layer data and can be considered essentially random. The example given here is illustrative only.</p> <h2>SUPPORT FILES</h2>
<p>The category file created for the <i>output</i> raster map layer describes the combinations of input map layer category values which generated each category. In the above example, the category labels would be: <br/>
</p>
<pre>          category   category
          value      label
          ______________________________
             0       layer1(0) layer2(1)
             1       layer1(0) layer2(2)
             2       layer1(1) layer2(1)
             3       layer1(1) layer2(2)
             4       layer1(2) layer2(4)
</pre>
<p>A random color table is also generated for the <i>output</i> map layer.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.covar,</i> <i>r.stats</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.cross source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
