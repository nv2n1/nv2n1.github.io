---
title: "r3.in.xyz(1)"
name: "r3-in-xyz"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-in-xyz/"
description: "r3.in.xyz – Create a 3D raster map from an assemblage of many coordinates using univariate statistics"
---

<p><i></i><b>r3.in.xyz</b> - Create a 3D raster map from an assemblage of many coordinates using univariate statistics</p> <h2>KEYWORDS</h2>
<p>raster3d, import, voxel, LIDAR, statistics, conversion, aggregation, binning</p> <h2>SYNOPSIS</h2>
<p>r3.in.xyz r3.in.xyz --help r3.in.xyz [-sgi] input=name output=name [method=string] [type=string] [separator=character] [x=integer] [y=integer] [z=integer] [value_column=integer] [vrange=min,max] [vscale=float] [percent=integer] [pth=integer] [trim=float] [workers=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Scan data file for extent then exit</dd> 
<dt><b>-g</b></dt> 
<dd>In scan mode, print using shell script style</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore broken lines</dd> 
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
<dd>ASCII file containing input data</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Statistic to use for raster values <br/> Options: <i>n, min, max, range, sum, mean, stddev, variance, coeff_var, median, percentile, skewness, trimmean</i> <br/> Default: <i>mean</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Storage type for resultant raster map <br/> Options: <i>float, double</i> <br/> Default: <i>float</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>x</b>=<i>integer</i></dt> 
<dd>Column number of x coordinates in input file (first column is 1) <br/> Default: <i>1</i></dd> 
<dt><b>y</b>=<i>integer</i></dt> 
<dd>Column number of y coordinates in input file <br/> Default: <i>2</i></dd> 
<dt><b>z</b>=<i>integer</i></dt> 
<dd>Column number of z coordinates in input file <br/> Default: <i>3</i></dd> 
<dt><b>value_column</b>=<i>integer</i></dt> 
<dd>Column number of data values in input file <br/> If not given or set to 0, the data points’ z-values are used <br/> Default: <i>0</i></dd> 
<dt><b>vrange</b>=<i>min,max</i></dt> 
<dd>Filter range for value column data (min,max)</dd> 
<dt><b>vscale</b>=<i>float</i></dt> 
<dd>Scaling factor to apply to value column data <br/> Default: <i>1.0</i></dd> 
<dt><b>percent</b>=<i>integer</i></dt> 
<dd>Percent of map to keep in memory <br/> Options: <i>1-100</i> <br/> Default: <i>100</i></dd> 
<dt><b>pth</b>=<i>integer</i></dt> 
<dd>pth percentile of the values <br/> Options: <i>1-100</i></dd> 
<dt><b>trim</b>=<i>float</i></dt> 
<dd>Discard &lt;trim&gt; percent of the smallest and &lt;trim&gt; percent of the largest observations <br/> Options: <i>0-50</i></dd> 
<dt><b>workers</b>=<i>integer</i></dt> 
<dd>Number of parallel processes to launch <br/> Options: <i>1-256</i> <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.in.xyz</i> imports sparse XYZ data from an ASCII file into a 3D raster map (voxels). It does this by running the <i>r.in.xyz</i> module multiple times for different z-ranges and then assembling the slices with <i>r.to.rast3</i>.</p>
<p>See the r.in.xyz help page for general parameter usage and tips.</p>
<p>The map is created using the rows, columns, and depths set by current region settings. Be sure to check and adjust these with the <i>g.region</i> module before performing the import.</p>
<p>You may either use the z-value as the data value for the voxel (e.g. with the ’n’ statistic), or alternately scan another column for the data values to bin into the voxels. This alternate data column can be both filtered by range and have a scaling factor applied to it.</p> <h2>NOTES</h2>
<p>The 2D and 3D horizontal region resolutions must match. See the EXAMPLES section below.</p>
<p>Unlike <i>r.in.xyz</i>, reading from stdin and z-scaling are not possible. Filtering by z-range is accomplished by setting the 3D region.</p>
<p>To enable parallel processing support, set the <b>workers=</b> option to match the number of CPUs or CPU-cores available on your system. Alternatively, the WORKERS environment variable can be set to the number of concurrent processes desired.</p>
<p>Points falling exactly on a vertical bound will belong to the depth band below them, except for points exactly on the top bound, which will belong to the top-most slice.</p>
<p>The script is expected to be nearly as efficient as if it was fully written in C.</p> <h2>EXAMPLE</h2>
<p>Using the Serpent Mound dataset. (see the GRASS LiDAR wiki page) <br/>
</p>
<pre>  #scan dataset for extent:
  r3.in.xyz -s in=Serpent_Mound_Model_LAS_Data.txt out=dummy \
     x=1 y=2 z=3 separator=space
  # set the 2D and 3D regions:
  g.region n=4323641.57 s=4320942.61 w=289020.90 e=290106.02 res=1 -a
  g.region b=166 t=216 res3=1 tbres=5 -3 -p
  r3.in.xyz in=Serpent_Mound_Model_LAS_Data.txt out=serpent3D \
     method=mean x=1 y=2 z=3 separator=space type=float
</pre>
<p>The same, but aggregate and store backscatter strength from column 5 into voxels in instead of the z-value: <br/>
</p>
<pre>  r3.in.xyz in=Serpent_Mound_Model_LAS_Data.txt out=serpent3D.bakscat \
     method=mean x=1 y=2 z=3 val=5 separator=space type=float
</pre> <h2>KNOWN ISSUES</h2>
<p><i>r.to.rast3</i> always creates a double output map regardless of input.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.in.xyz,</i> <i>r.to.rast3</i> <i></i></p> <h2>AUTHOR</h2>
<p>Hamish Bowman <br/> <i>Dunedin, New Zealand</i></p> <h2>SOURCE CODE</h2>
<p>Available at: r3.in.xyz source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
