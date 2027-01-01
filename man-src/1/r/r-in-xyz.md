---
title: "r.in.xyz(1)"
name: "r-in-xyz"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-xyz/"
description: "r.in.xyz – Creates a raster map from an assemblage of many coordinates using univariate statistics."
---

<p><i></i><b>r.in.xyz</b> - Creates a raster map from an assemblage of many coordinates using univariate statistics.</p> <h2>KEYWORDS</h2>
<p>raster, import, statistics, conversion, aggregation, binning, ASCII, LIDAR</p> <h2>SYNOPSIS</h2>
<p>r.in.xyz r.in.xyz --help r.in.xyz [-sgi] input=name output=name [method=string] [separator=character] [x=integer] [y=integer] [z=integer] [skip=integer] [zrange=min,max] [zscale=float] [value_column=integer] [vrange=min,max] [vscale=float] [type=string] [percent=integer] [pth=integer] [trim=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>ASCII file containing input data (or &quot;-&quot; to read from stdin)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Statistic to use for raster values <br/> Options: <i>n, min, max, range, sum, mean, stddev, variance, coeff_var, median, percentile, skewness, trimmean</i> <br/> Default: <i>mean</i> <br/> <b>n</b>: Number of points in cell <br/> <b>min</b>: Minimum value of point values in cell <br/> <b>max</b>: Maximum value of point values in cell <br/> <b>range</b>: Range of point values in cell <br/> <b>sum</b>: Sum of point values in cell <br/> <b>mean</b>: Mean (average) value of point values in cell <br/> <b>stddev</b>: Standard deviation of point values in cell <br/> <b>variance</b>: Variance of point values in cell <br/> <b>coeff_var</b>: Coefficient of variance of point values in cell <br/> <b>median</b>: Median value of point values in cell <br/> <b>percentile</b>: Pth (nth) percentile of point values in cell <br/> <b>skewness</b>: Skewness of point values in cell <br/> <b>trimmean</b>: Trimmed mean of point values in cell</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>x</b>=<i>integer</i></dt> 
<dd>Column number of x coordinates in input file (first column is 1) <br/> Default: <i>1</i></dd> 
<dt><b>y</b>=<i>integer</i></dt> 
<dd>Column number of y coordinates in input file <br/> Default: <i>2</i></dd> 
<dt><b>z</b>=<i>integer</i></dt> 
<dd>Column number of data values in input file <br/> If a separate value column is given, this option refers to the z-coordinate column to be filtered by the zrange option <br/> Default: <i>3</i></dd> 
<dt><b>skip</b>=<i>integer</i></dt> 
<dd>Number of header lines to skip at top of input file <br/> Default: <i>0</i></dd> 
<dt><b>zrange</b>=<i>min,max</i></dt> 
<dd>Filter range for z data (min,max)</dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Scale to apply to z data <br/> Default: <i>1.0</i></dd> 
<dt><b>value_column</b>=<i>integer</i></dt> 
<dd>Alternate column number of data values in input file <br/> If not given (or set to 0) the z-column data is used <br/> Default: <i>0</i></dd> 
<dt><b>vrange</b>=<i>min,max</i></dt> 
<dd>Filter range for alternate value column data (min,max)</dd> 
<dt><b>vscale</b>=<i>float</i></dt> 
<dd>Scale to apply to alternate value column data <br/> Default: <i>1.0</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of raster map to be created <br/> Storage type for resultant raster map <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> Default: <i>FCELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd> 
<dt><b>percent</b>=<i>integer</i></dt> 
<dd>Percent of map to keep in memory <br/> Options: <i>1-100</i> <br/> Default: <i>100</i></dd> 
<dt><b>pth</b>=<i>integer</i></dt> 
<dd>Pth percentile of the values <br/> Options: <i>1-100</i></dd> 
<dt><b>trim</b>=<i>float</i></dt> 
<dd>Discard &lt;trim&gt; percent of the smallest and &lt;trim&gt; percent of the largest observations <br/> Options: <i>0-50</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r.in.xyz</i> module will load and bin ungridded x,y,z ASCII data into a new raster map. The user may choose from a variety of statistical methods in creating the new raster. Gridded data provided as a stream of x,y,z points may also be imported.</p>
<p>Please note that the current region extents and resolution are used for the import. It is therefore recommended to first use the <b>-s</b> flag to get the extents of the input points to be imported, then adjust the current region accordingly, and only then proceed with the actual import.</p>
<p><i>r.in.xyz</i> is designed for processing massive point cloud datasets, for example raw LIDAR or sidescan sonar swath data. It has been tested with datasets as large as tens of billion of points (705GB in a single file).</p>
<p>Available statistics for populating the raster are (<b>method</b>):</p>

<table> <tr> <td><i>n</i></td> <td> </td> <td>number of points in cell</td> </tr> <tr> <td><i>min</i></td> <td> </td> <td>minimum value of points in cell</td> </tr> <tr> <td><i>max</i></td> <td> </td> <td>maximum value of points in cell</td> </tr> <tr> <td><i>range</i></td> <td> </td> <td>range of points in cell</td> </tr> <tr> <td><i>sum</i></td> <td> </td> <td>sum of points in cell</td> </tr> <tr> <td><i>mean</i></td> <td> </td> <td>average value of points in cell</td> </tr> <tr> <td><i>stddev</i></td> <td> </td> <td>standard deviation of points in cell</td> </tr> <tr> <td><i>variance</i></td> <td> </td> <td>variance of points in cell</td> </tr> <tr> <td><i>coeff_var</i></td> <td> </td> <td>coefficient of variance of points in cell</td> </tr> <tr> <td><i>median</i></td> <td> </td> <td>median value of points in cell</td> </tr> <tr> <td><i>percentile</i> </td> <td> </td> <td>p<i>th</i> percentile of points in cell</td> </tr> <tr> <td><i>skewness</i></td> <td> </td> <td>skewness of points in cell</td> </tr> <tr> <td><i>trimmean</i></td> <td> </td> <td>trimmed mean of points in cell</td> </tr>
</table> <ul> <li><i>Variance</i> and derivatives use the biased estimator (n). [subject to change]</li> <li><i>Coefficient of variance</i> is given in percentage and defined as (stddev/mean)*100.</li>
</ul> <p>It is also possible to bin and store another data column (e.g. backscatter) while simultaneously filtering and scaling both the data column values and the z range.</p> <h2>NOTES</h2> <h3>Gridded data</h3>
<p>If data is known to be on a regular grid <i>r.in.xyz</i> can reconstruct the map perfectly as long as some care is taken to set up the region correctly and that the data’s native map projection is used. A typical method would involve determining the grid resolution either by examining the data’s associated documentation or by studying the text file. Next scan the data with <i>r.in.xyz</i>’s <b>-s</b> (or <b>-g</b>) flag to find the input data’s bounds. GRASS uses the cell-center raster convention where data points fall within the center of a cell, as opposed to the grid-node convention. Therefore you will need to grow the region out by half a cell in all directions beyond what the scan found in the file. After the region bounds and resolution are set correctly with <i>g.region</i>, run <i>r.in.xyz</i> using the <i>n</i> method and verify that n=1 at all places. <i>r.univar</i> can help. Once you are confident that the region exactly matches the data proceed to run <i>r.in.xyz</i> using one of the <i>mean,</i> <i>min, max</i>, or <i>median</i> methods. With n=1 throughout, the result should be identical regardless of which of those methods are used.</p> <h3>Memory use</h3>
<p>While the <b>input</b> file can be arbitrarily large, <i>r.in.xyz</i> will use a large amount of system memory for large raster regions (10000x10000). If the module refuses to start complaining that there isn’t enough memory, use the <b>percent</b> parameter to run the module in several passes. In addition using a less precise map format (CELL [integer] or FCELL [floating point]) will use less memory than a DCELL [double precision floating point] <b>output</b> map. Methods such as <i>n,</i> <i>min, max, sum</i> will also use less memory, while <i>stddev, variance,</i> <i>and coeff_var</i> will use more. The aggregate functions <i>median, percentile, skewness</i> and <i>trimmed mean</i> will use even more memory and may not be appropriate for use with arbitrarily large input files.</p>
<p>The default map <b>type</b>=FCELL is intended as compromise between preserving data precision and limiting system resource consumption. If reading data from a stdin stream, the program can only run using a single pass.</p> <h3>Setting region bounds and resolution</h3>
<p>You can use the <b>-s</b> scan flag to find the extent of the input data (and thus point density) before performing the full import. Use <i>g.region</i> to adjust the region bounds to match. The <b>-g</b> shell style flag prints the extent suitable as parameters for <i>g.region</i>. A suitable resolution can be found by dividing the number of input points by the area covered. e.g. <br/>
</p>
<pre>wc -l inputfile.txt
g.region -p
# points_per_cell = n_points / (rows * cols)
g.region -e
# UTM project:
# points_per_sq_m = n_points / (ns_extent * ew_extent)
# Lat/Lon project:
# points_per_sq_m = n_points / (ns_extent * ew_extent*cos(lat) * (1852*60)^2)
</pre>
<p>If you only intend to interpolate the data with <i>r.to.vect</i> and <i>v.surf.rst</i>, then there is little point to setting the region resolution so fine that you only catch one data point per cell -- you might as well use &quot;v.in.ascii -zbt&quot; directly.</p> <h3>Filtering</h3>
<p>Points falling outside the current region will be skipped. This includes points falling <i>exactly</i> on the southern region bound. (to capture those adjust the region with &quot;g.region s=s-0.000001&quot;; see <i>g.region</i>)</p>
<p>Blank lines and comment lines starting with the hash symbol (#) will be skipped.</p>
<p>The <b>zrange</b> parameter may be used for filtering the input data by vertical extent. Example uses might include preparing multiple raster sections to be combined into a 3D raster array with <i>r.to.rast3</i>, or for filtering outliers on relatively flat terrain.</p>
<p>In varied terrain the user may find that <i>min</i> maps make for a good noise filter as most LIDAR noise is from premature hits. The <i>min</i> map may also be useful to find the underlying topography in a forested or urban environment if the cells are over sampled.</p>
<p>The user can use a combination of <i>r.in.xyz</i> <b>output</b> maps to create custom filters. e.g. use <i>r.mapcalc</i> to create a mean-(2*stddev) map. [In this example the user may want to include a lower bound filter in <i>r.mapcalc</i> to remove highly variable points (small <i>n</i>) or run <i>r.neighbors</i> to smooth the stddev map before further use.]</p> <h3>Alternate value column</h3>
<p>The <b>value_column</b> parameter can be used in specialized cases when you want to filter by z-range but bin and store another column’s data. For example if you wanted to look at backscatter values between 1000 and 1500 meters elevation. This is particularly useful when using <i>r.in.xyz</i> to prepare depth slices for a 3D raster — the <b>zrange</b> option defines the depth slice but the data values stored in the voxels describe an additional dimension. As with the z column, a filtering range and scaling factor may be applied.</p> <h3>Reprojection</h3>
<p>If the raster map is to be reprojected, it may be more appropriate to reproject the input points with <i>m.proj</i> or <i>cs2cs</i> before running <i>r.in.xyz</i>.</p> <h3>Interpolation into a DEM</h3>
<p>The vector engine’s topographic abilities introduce a finite memory overhead per vector point which will typically limit a vector map to approximately 3 million points (~ 1750^2 cells). If you want more, use the <i>r.to.vect</i> <b>-b</b> flag to skip building topology. Without topology, however, all you’ll be able to do with the vector map is display with <i>d.vect</i> and interpolate with <i>v.surf.rst</i>. Run <i>r.univar</i> on your raster map to check the number of non-NULL cells and adjust bounds and/or resolution as needed before proceeding.</p>
<p>Typical commands to create a DEM using a regularized spline fit: <br/>
</p>
<pre>r.univar lidar_min
r.to.vect -z type=point in=lidar_min out=lidar_min_pt
v.surf.rst in=lidar_min_pt elev=lidar_min.rst
</pre> <h3>Import of x,y,string data</h3>
<p><i>r.in.xyz</i> is expecting numeric values as z column. In order to perform a occurrence count operation even on x,y data with non-numeric attribute(s), the data can be imported using either the x or y coordinate as a fake z column for <b>method</b>=n (count number of points per grid cell), the z values are ignored anyway.</p> <h2>EXAMPLES</h2> <h3>Import of x,y,z ASCII into DEM</h3>
<p>Sometimes elevation data are delivered as x,y,z ASCII files instead of a raster matrix. The import procedure consists of a few steps: calculation of the map extent, setting of the computational region accordingly with an additional extension into all directions by half a raster cell in order to register the elevation points at raster cell centers.</p>
<p>Note: if the z column is separated by several spaces from the coordinate columns, it may be sufficient to adapt the <b>z</b> position value. <br/>
</p>
<pre># Important: observe the raster spacing from the ASCII file:
# ASCII file format (example):
# 630007.5 228492.5 141.99614
# 630022.5 228492.5 141.37904
# 630037.5 228492.5 142.29822
# 630052.5 228492.5 143.97987
# ...
# In this example the distance is 15m in x and y direction.
# detect extent, print result as g.region parameters
r.in.xyz input=elevation.xyz separator=space -s -g
# ... n=228492.5 s=215007.5 e=644992.5 w=630007.5 b=55.578793 t=156.32986
# set computational region, along with the actual raster resolution
# as defined by the point spacing in the ASCII file:
g.region n=228492.5 s=215007.5 e=644992.5 w=630007.5 res=15 -p
# now enlarge computational region by half a raster cell (here 7.5m) to
# store the points as cell centers:
g.region n=n+7.5 s=s-7.5 w=w-7.5 e=e+7.5 -p
# import XYZ ASCII file, with z values as raster cell values
r.in.xyz input=elevation.xyz separator=space method=mean output=myelev
# univariate statistics for verification of raster values
r.univar myelev
</pre> <h3>Import of LiDAR data and DEM creation</h3>
<p>Import the Jockey’s Ridge, NC, LIDAR dataset (compressed file &quot;lidaratm2.txt.gz&quot;), and process it into a clean DEM: <br/>
</p>
<pre># scan and set region bounds
r.in.xyz -s -g separator=&quot;,&quot; in=lidaratm2.txt
g.region n=35.969493 s=35.949693 e=-75.620999 w=-75.639999
g.region res=0:00:00.075 -a
# create &quot;n&quot; map containing count of points per cell for checking density
r.in.xyz in=lidaratm2.txt out=lidar_n separator=&quot;,&quot; method=n zrange=-2,50
# check point density [rho = n_sum / (rows*cols)]
r.univar lidar_n
# create &quot;min&quot; map (elevation filtered for premature hits)
r.in.xyz in=lidaratm2.txt out=lidar_min separator=&quot;,&quot; method=min zrange=-2,50
# set computational region to area of interest
g.region n=35:57:56.25N s=35:57:13.575N w=75:38:23.7W e=75:37:15.675W
# check number of non-null cells (try and keep under a few million)
r.univar lidar_min
# convert to points
r.to.vect -z type=point in=lidar_min out=lidar_min_pt
# interpolate using a regularized spline fit
v.surf.rst in=lidar_min_pt elev=lidar_min.rst
# set color scale to something interesting
r.colors lidar_min.rst rule=bcyr -n -e
# prepare a 1:1:1 scaled version for NVIZ visualization (for lat/lon input)
r.mapcalc &quot;lidar_min.rst_scaled = lidar_min.rst / (1852*60)&quot;
r.colors lidar_min.rst_scaled rule=bcyr -n -e
</pre> <h2>TODO</h2> <dl> 
<dt>•</dt> 
<dd>Support for multiple map output from a single run. <br/> method=string[,string,...] output=name[,name,...] <br/> This can be easily handled by a wrapper script, with the added benefit of it being very simple to parallelize that way.</dd>
</dl> <h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>&quot;nan&quot; can leak into <i>coeff_var</i> maps. <br/> Cause unknown. Possible work-around: &quot;r.null setnull=nan&quot;</dd>
</dl> <p>If you encounter any problems (or solutions!) please contact the GRASS Development Team.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>m.proj,</i> <i>r.fillnulls,</i> <i>r.in.ascii,</i> <i>r.in.pdal,</i> <i>r3.in.xyz,</i> <i>r.mapcalc,</i> <i>r.neighbors,</i> <i>r.out.xyz,</i> <i>r.to.rast3,</i> <i>r.to.vect,</i> <i>r.univar,</i> <i>v.in.ascii,</i> <i>v.surf.rst</i> <i></i></p>
<p><i></i> <i>v.lidar.correction,</i> <i>v.lidar.edgedetection,</i> <i>v.lidar.growing,</i> <i>v.outlier,</i> <i>v.surf.bspline</i> <i></i></p>
<p><i>pv</i> - The UNIX pipe viewer utility</p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHORS</h2>
<p>Hamish Bowman, Department of Marine Science, University of Otagom New Zealand <br/> Extended by Volker Wichmann to support the aggregate functions <i>median, percentile, skewness</i> and <i>trimmed mean</i>.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.xyz source code (history)</p>
<p>Latest change: Tuesday Dec 23 01:01:29 2025 in commit: bd72a099936e70015686f5793bbc8eac9be0b901</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
