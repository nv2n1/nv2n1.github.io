---

title: "gdal_grid(1)"
name: "gdal_grid"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_grid/"
description: "gdal_grid – Creates regular grid from the scattered data."
---

<p>gdal_grid – Creates regular grid from the scattered data.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_grid [--help] [--help-general]
          [-ot {Byte/Int16/UInt16/UInt32/Int32/Float32/Float64/
          CInt16/CInt32/CFloat32/CFloat64}]
          [-oo &lt;NAME&gt;=&lt;VALUE&gt;]...
          [-of &lt;format&gt;] [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
          [-zfield &lt;field_name&gt;] [-z_increase &lt;increase_value&gt;] [-z_multiply &lt;multiply_value&gt;]
          [-a_srs &lt;srs_def&gt;] [-spat &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]
          [-clipsrc &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;|&lt;WKT&gt;|&lt;datasource&gt;|spat_extent]
          [-clipsrcsql &lt;sql_statement&gt;] [-clipsrclayer &lt;layer&gt;]
          [-clipsrcwhere &lt;expression&gt;]
          [-l &lt;layername&gt;]... [-where &lt;expression&gt;] [-sql &lt;select_statement&gt;]
          [-txe &lt;xmin&gt; &lt;xmax&gt;] [-tye &lt;ymin&gt; &lt;ymax&gt;] [-tr &lt;xres&gt; &lt;yres&gt;] [-outsize &lt;xsize&gt; &lt;ysize&gt;]
          [-a {&lt;algorithm&gt;[[:&lt;parameter1&gt;=&lt;value1&gt;]...]}] [-q]
          &lt;src_datasource&gt; &lt;dst_filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program creates a regular grid (raster) from the scattered data read from the OGR datasource. Input data will be interpolated to fill grid nodes with values, you can choose from various interpolation methods.</p>
<p>It is possible to set the <i>GDAL_NUM_THREADS</i> configuration option to parallelize the processing. The value to specify is the number of worker threads, or <b>ALL_CPUS</b> to use all the cores/CPUs of the computer.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vector grid</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output image bands to have a specific data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b>.</dd>
</dl><p>If not set then a default type is used, which might not be supported by the relevant driver, causing a error.</p> <dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-txe &lt;xmin&gt; &lt;xmax&gt;</b></dt> 
<dd>Set georeferenced X extents of output file to be created.</dd>
</dl><dl> 
<dt><b>-tye &lt;ymin&gt; &lt;ymax&gt;</b></dt> 
<dd>Set georeferenced Y extents of output file to be created.</dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt;</b></dt> 
<dd>Set output file resolution (in target georeferenced units). Note that <i>-tr</i> just works in combination with a valid input from <i>-txe</i> and <i>-tye</i> <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-outsize &lt;xsize&gt; &lt;ysize&gt;</b></dt> 
<dd>Set the size of the output file in pixels and lines. Note that <i>-outsize</i> cannot be used with <i>-tr</i></dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Override the projection for the output file. The <i>srs_def</i> may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. No reprojection is done.</dd>
</dl><dl> 
<dt><b>-zfield &lt;field_name&gt;</b></dt> 
<dd>Identifies an attribute field on the features to be used to get a Z value from. This value overrides the Z value read from the feature geometry record (naturally, if you have a Z value in the geometry, otherwise you have no choice and should specify a field name containing a Z value).</dd>
</dl><dl> 
<dt><b>-z_increase &lt;increase_value&gt;</b></dt> 
<dd>Addition to the attribute field on the features to be used to get a Z value from. The addition should be the same unit as the Z value. The result value will be Z value + Z increase value. The default value is 0.</dd>
</dl><dl> 
<dt><b>-z_multiply &lt;multiply_value&gt;</b></dt> 
<dd>This is multiplication ratio for the Z field. This can be used for a shift from e.g. feet to meters or from elevation to depth. The result value will be (Z value + Z increase value) * Z multiply value. The default value is 1.</dd>
</dl><dl> 
<dt><b>-a {&lt;algorithm&gt;[[:&lt;parameter1&gt;=&lt;value1&gt;]...]}</b></dt> 
<dd>Set the interpolation algorithm or data metric name and (optionally) its parameters. See the <i>Interpolation algorithms</i> and <i>Data metrics</i> sections for further discussion of available options.</dd>
</dl><dl> 
<dt><b>-spat &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>Adds a spatial filter to select only features contained within the bounding box described by (xmin, ymin) - (xmax, ymax).</dd>
</dl><dl> 
<dt><b>-clipsrc [&lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]|&lt;WKT&gt;|&lt;datasource&gt;|spat_extent</b></dt> 
<dd>Adds a spatial filter to select only features contained within the specified bounding box (expressed in source SRS), WKT geometry (POLYGON or MULTIPOLYGON), from a datasource or to the spatial extent of the <i>-spat</i> option if you use the <b>spat_extent</b> keyword. When specifying a datasource, you will generally want to use it in combination with the <i>-clipsrclayer</i>, <i>-clipsrcwhere</i> or <i>-clipsrcsql</i> options.</dd>
</dl><dl> 
<dt><b>-clipsrcsql &lt;sql_statement&gt;</b></dt> 
<dd>Select desired geometries using an SQL query instead.</dd>
</dl><dl> 
<dt><b>-clipsrclayer &lt;layername&gt;</b></dt> 
<dd>Select the named layer from the source clip datasource.</dd>
</dl><dl> 
<dt><b>-clipsrcwhere &lt;expression&gt;</b></dt> 
<dd>Restrict desired geometries based on an attribute query.</dd>
</dl><dl> 
<dt><b>-l &lt;layername&gt;</b></dt> 
<dd>Indicates the layer(s) from the datasource that will be used for input features. May be specified multiple times, but at least one layer name or a <i>-sql</i> option must be specified.</dd>
</dl><dl> 
<dt><b>-where &lt;expression&gt;</b></dt> 
<dd>An optional SQL WHERE style query expression to be applied to select features to process from the input layer(s).</dd>
</dl><dl> 
<dt><b>-sql &lt;select_statement&gt;</b></dt> 
<dd>An SQL statement to be evaluated against the datasource to produce a virtual layer of features to be processed.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.7.  <p>Source dataset open option (format specific)</p> </dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>&lt;src_datasource&gt;</b></dt> 
<dd>Any OGR supported readable datasource.</dd>
</dl><dl> 
<dt><b>&lt;dst_filename&gt;</b></dt> 
<dd>The GDAL supported output file.</dd>
</dl><h2>INTERPOLATION ALGORITHMS</h2>
<p>There are a number of interpolation algorithms to choose from.</p>
<p>More details about them can also be found in <i>GDAL Grid Tutorial</i></p> <h3>invdist</h3>
<p>Inverse distance to a power. This is the default algorithm. It has the following parameters:</p> <ul> <li><b>power</b>: Weighting power (default 2.0).</li> <li><b>smoothing</b>: Smoothing parameter (default 0.0).</li> <li><b>radius1</b>: The first radius (X axis if rotation angle is 0) of the search ellipse. Set this parameter to zero to use the whole point array. Default is 0.0.</li> <li><b>radius2</b>: The second radius (Y axis if rotation angle is 0) of the search ellipse. Set this parameter to zero to use the whole point array. Default is 0.0.</li> <li><b>radius</b>: Set first and second radius (mutually exclusive with radius1 and radius2). Default is 0.0. Added in GDAL 3.6</li> <li><b>angle</b>: Angle of search ellipse rotation in degrees (counter clockwise, default 0.0).</li> <li><b>max_points</b>: Maximum number of data points to use. Do not search for more points than this number. This is only used if the search ellipse is set (both radii are non-zero). Zero means that all found points should be used. Default is 0.</li> <li><b>min_points</b>: Minimum number of data points to use. If less amount of points found the grid node considered empty and will be filled with NODATA marker. This is only used if search ellipse is set (both radii are non-zero). Default is 0.</li> <li><b>max_points_per_quadrant</b>: Maximum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. When specified, this actually uses invdistnn implementation.</li> <li><b>min_points_per_quadrant</b>: Minimum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. When specified, this actually uses invdistnn implementation.</li> <li><b>nodata</b>: NODATA marker to fill empty points (default 0.0).</li>
</ul><h3>invdistnn</h3>
<p>Inverse distance to a power with nearest neighbor searching, ideal when max_points is used. It has following parameters:</p> <ul> <li><b>power</b>: Weighting power (default 2.0).</li> <li><b>smoothing</b>: Smoothing parameter (default 0.0).</li> <li><b>radius</b>: The radius of the search circle, which should be non-zero. Default is 1.0.</li> <li><b>max_points</b>: Maximum number of data points to use. Do not search for more points than this number. Found points will be ranked from nearest to furthest distance when weighting. Default is 12.</li> <li><b>min_points</b>: Minimum number of data points to use. If less amount of points found the grid node is considered empty and will be filled with NODATA marker. Default is 0.</li> <li><b>max_points_per_quadrant</b>: Maximum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</li> <li><b>min_points_per_quadrant</b>: Minimum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. If that number is not reached, the point being interpolated will be set with the NODATA marker. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</li> <li><b>nodata</b>: NODATA marker to fill empty points (default 0.0).</li>
</ul><p>When <b>min_points_per_quadrant</b> or <b>max_points_per_quadrant</b> is specified, the search will start with the closest point to the point being interpolated from the first quadrant, then the closest point to the point being interpolated from the second quadrant, etc. up to the 4th quadrant, and will continue with the next closest point in the first quadrant, etc. until <b>max_points</b> and/or <b>max_points_per_quadrant</b> thresholds are reached.</p> <h3>average</h3>
<p>Moving average algorithm. It has following parameters:</p> <ul> <li><b>radius1</b>: The first radius (X axis if rotation angle is 0) of search ellipse. Set this parameter to zero to use whole point array. Default is 0.0.</li> <li><b>radius2</b>: The second radius (Y axis if rotation angle is 0) of search ellipse. Set this parameter to zero to use whole point array. Default is 0.0.</li> <li><b>radius</b>: Set first and second radius (mutually exclusive with radius1 and radius2). Default is 0.0. Added in GDAL 3.6</li> <li><b>angle</b>: Angle of search ellipse rotation in degrees (counter clockwise, default 0.0).</li> <li><b>max_points</b>: Maximum number of data points to use. Do not search for more points than this number. Found points will be ranked from nearest to furthest distance when weighting. Default is 0. Added in GDAL 3.6 Only taken into account if one or both of <b>min_points_per_quadrant</b> or <b>max_points_per_quadrant</b> is specified</li> <li><b>min_points</b>: Minimum number of data points to use. If less amount of points found the grid node considered empty and will be filled with NODATA marker. Default is 0.</li> <li><b>max_points_per_quadrant</b>: Maximum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</li> <li><b>min_points_per_quadrant</b>: Minimum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. If that number is not reached, the point being interpolated will be set with the NODATA marker. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</li> <li><b>nodata</b>: NODATA marker to fill empty points (default 0.0).</li>
</ul><p>Note, that it is essential to set search ellipse for moving average method. It is a window that will be averaged when computing grid nodes values.</p>
<p>When <b>min_points_per_quadrant</b> or <b>max_points_per_quadrant</b> is specified, the search will start with the closest point to the point being interpolated from the first quadrant, then the closest point to the point being interpolated from the second quadrant, etc. up to the 4th quadrant, and will continue with the next closest point in the first quadrant, etc. until <b>max_points</b> and/or <b>max_points_per_quadrant</b> thresholds are reached.</p> <h3>nearest</h3>
<p>Nearest neighbor algorithm. It has following parameters:</p> <ul> <li><b>radius1</b>: The first radius (X axis if rotation angle is 0) of search ellipse. Set this parameter to zero to use whole point array. Default is 0.0.</li> <li><b>radius2</b>: The second radius (Y axis if rotation angle is 0) of search ellipse. Set this parameter to zero to use whole point array. Default is 0.0.</li> <li><b>radius</b>: Set first and second radius (mutually exclusive with radius1 and radius2). Default is 0.0. Added in GDAL 3.6</li> <li><b>angle</b>: Angle of search ellipse rotation in degrees (counter clockwise, default 0.0).</li> <li><b>nodata</b>: NODATA marker to fill empty points (default 0.0).</li>
</ul><h3>linear</h3>
<p>Linear interpolation algorithm.</p>
<p>The Linear method performs linear interpolation by computing a Delaunay triangulation of the point cloud, finding in which triangle of the triangulation the point is, and by doing linear interpolation from its barycentric coordinates within the triangle. If the point is not in any triangle, depending on the radius, the algorithm will use the value of the nearest point or the nodata value.</p>
<p>It has following parameters:</p> <ul> <li><b>radius</b>: In case the point to be interpolated does not fit into a triangle of the Delaunay triangulation, use that maximum distance to search a nearest neighbour, or use nodata otherwise. If set to -1, the search distance is infinite. If set to 0, nodata value will be always used. Default is -1.</li> <li><b>nodata</b>: NODATA marker to fill empty points (default 0.0).</li>
</ul><h2>DATA METRICS</h2>
<p>Besides the interpolation functionality <b>gdal_grid</b> can be used to compute some data metrics using the specified window and output grid geometry. These metrics are:</p> <ul> <li><b>minimum</b>: Minimum value found in grid node search ellipse.</li> <li><b>maximum</b>: Maximum value found in grid node search ellipse.</li> <li><b>range</b>: A difference between the minimum and maximum values found in grid node search ellipse.</li> <li><b>count</b>: A number of data points found in grid node search ellipse.</li> <li><b>average_distance</b>: An average distance between the grid node (center of the search ellipse) and all of the data points found in grid node search ellipse.</li> <li><b>average_distance_pts</b>: An average distance between the data points found in grid node search ellipse. The distance between each pair of points within ellipse is calculated and average of all distances is set as a grid node value.</li>
</ul><p>All the metrics have the same set of options:</p> <ul> <li><b>radius1</b>: The first radius (X axis if rotation angle is 0) of search ellipse. Set this parameter to zero to use whole point array. Default is 0.0.</li> <li><b>radius2</b>: The second radius (Y axis if rotation angle is 0) of search ellipse. Set this parameter to zero to use whole point array. Default is 0.0.</li> <li><b>radius</b>: Set first and second radius (mutually exclusive with radius1 and radius2). Default is 0.0. Added in GDAL 3.6</li> <li><b>angle</b>: Angle of search ellipse rotation in degrees (counter clockwise, default 0.0).</li> <li><b>min_points</b>: Minimum number of data points to use. If less amount of points found the grid node considered empty and will be filled with NODATA marker. This is only used if search ellipse is set (both radii are non-zero). Default is 0.</li> <li><b>max_points_per_quadrant</b>: Maximum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</li> <li><b>min_points_per_quadrant</b>: Minimum number of data points to use per quadrant. Default is 0. Added in GDAL 3.6. If that number is not reached, the point being interpolated will be set with the NODATA marker. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</li> <li><b>nodata</b>: NODATA marker to fill empty points (default 0.0).</li>
</ul><p>When <b>min_points_per_quadrant</b> or <b>max_points_per_quadrant</b> is specified, the search will start with the closest point to the point being interpolated from the first quadrant, then the closest point to the point being interpolated from the second quadrant, etc. up to the 4th quadrant, and will continue with the next closest point in the first quadrant, etc. until <b>max_points</b> and/or <b>max_points_per_quadrant</b> thresholds are reached.</p> <h2>READING COMMA SEPARATED VALUES</h2>
<p>Often you have a text file with a list of comma separated XYZ values to work with (so called CSV file). You can easily use that kind of data source in <b>gdal_grid</b>. All you need is to create a virtual dataset header (VRT) for your CSV file and use it as an input datasource for <b>gdal_grid</b>. You can find details on the VRT format on the <i>VRT -- OGR Virtual Format</i> description page.</p>
<p>Here is a small example. Let's say we have a CSV file called <i>dem.csv</i> containing</p> 
<pre>Easting,Northing,Elevation
86943.4,891957,139.13
87124.3,892075,135.01
86962.4,892321,182.04
87077.6,891995,135.01
...
</pre>
<p>For the above data we will create a <i>dem.vrt</i> header with the following content:</p> 
<pre>&lt;OGRVRTDataSource&gt;
    &lt;OGRVRTLayer name=&quot;dem&quot;&gt;
        &lt;SrcDataSource&gt;dem.csv&lt;/SrcDataSource&gt;
        &lt;GeometryType&gt;wkbPoint&lt;/GeometryType&gt;
        &lt;GeometryField encoding=&quot;PointFromColumns&quot; x=&quot;Easting&quot; y=&quot;Northing&quot; z=&quot;Elevation&quot;/&gt;
    &lt;/OGRVRTLayer&gt;
&lt;/OGRVRTDataSource&gt;
</pre>
<p>This description specifies so called 2.5D geometry with three coordinates X, Y and Z. The Z value will be used for interpolation. Now you can use <i>dem.vrt</i> with all OGR programs (start with <i>ogrinfo</i> to test that everything works fine). The datasource will contain a single layer called <i>&quot;dem&quot;</i> filled with point features constructed from values in the CSV file. Using this technique you can handle CSV files with more than three columns, switch columns, etc. OK, now the final step:</p> 
<pre>gdal_grid dem.vrt demv.tif
</pre>
<p>Or, if we do not wish to use a VRT file:</p> 
<pre>gdal_grid -l dem -oo X_POSSIBLE_NAMES=Easting \
-oo Y_POSSIBLE_NAMES=Northing -zfield Elevation dem.csv dem.tif
</pre>
<p>If your CSV file does not contain column headers then it can be handled in the VRT file in the following way:</p> 
<pre>&lt;GeometryField encoding=&quot;PointFromColumns&quot; x=&quot;field_1&quot; y=&quot;field_2&quot; z=&quot;field_3&quot;/&gt;
</pre>
<p>The <i>Comma Separated Value (.csv)</i> description page contains details on CSV format supported by GDAL/OGR.</p> <h2>CREATING MULTIBAND FILES</h2>
<p>Creating multiband files is not directly possible with gdal_grid. One might use gdal_grid multiple times to create one band per file, and then use <i>gdalbuildvrt</i> -separate and then <i>gdal_translate</i>:</p> 
<pre>gdal_grid ... 1.tif; gdal_grid ... 2.tif; gdal_grid ... 3.tif
gdalbuildvrt -separate 123.vrt 1.tif 2.tif 3.tif
gdal_translate 123.vrt 123.tif
</pre>
<p>Or just use <i>gdal_merge</i>, to combine the one-band files into a single one:</p> 
<pre>gdal_grid ... a.tif; gdal_grid ... b.tif; gdal_grid ... c.tif
gdal_merge -separate a.tif b.tif c.tif -o d.tif
</pre>
<h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALGrid()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Create a raster from a VRT datasource using inverse distance to a power</h3> 
<pre>gdal_grid -a invdist:power=2.0:smoothing=1.0 -txe 85000 89000 -tye 894000 890000 \
    -outsize 400 400 -of GTiff -ot Float64 -l dem dem.vrt dem.tiff
</pre>
<p>This example creates a raster TIFF file from the VRT datasource described in <i>Reading comma separated values</i> section using the inverse distance to a power method. Values to interpolate will be read from Z value of geometry record.</p> <h3>Example 2: Read values to interpolate from an attribute field</h3> 
<pre>gdal_grid -zfield &quot;Elevation&quot; -a invdist:power=2.0:smoothing=1.0 -txe 85000 89000 \
    -tye 894000 890000 -outsize 400 400 -of GTiff -ot Float64 -l dem dem.vrt \
    dem.tiff --config GDAL_NUM_THREADS ALL_CPUS
</pre>
<p>This command does the same thing as the previous one, but reads values to interpolate from the attribute field specified with <b>-zfield</b> option instead of geometry record. So in this case X and Y coordinates are being taken from geometry and Z is being taken from the <i>&quot;Elevation&quot;</i> field. The <i>GDAL_NUM_THREADS</i> is also set to parallelize the computation.</p> <h2>AUTHOR</h2>
<p>Andrey Kiselev &lt;dron@ak4719.spb.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
