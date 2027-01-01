---
title: "gdal-vector-grid(1)"
name: "gdal-vector-grid"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-grid/"
description: "gdal-vector-grid – Create a regular grid from scattered points"
---

<p>gdal-vector-grid – Create a regular grid from scattered points</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector grid &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - average:                 Create a regular grid from scattered points using moving average interpolation.
  - average-distance:        Create a regular grid from scattered points using the average distance between the grid node (center of the search ellipse) and all of the data points in the search ellipse.
  - average-distance-points: Create a regular grid from scattered points using the average distance between the data points in the search ellipse.
  - count:                   Create a regular grid from scattered points using the number of points in the search ellipse.
  - invdist:                 Create a regular grid from scattered points using weighted inverse distance interpolation.
  - invdistnn:               Create a regular grid from scattered points using weighted inverse distance interpolation nearest neighbour.
  - linear:                  Create a regular grid from scattered points using linear/barycentric interpolation.
  - maximum:                 Create a regular grid from scattered points using the maximum value in the search ellipse.
  - minimum:                 Create a regular grid from scattered points using the minimum value in the search ellipse.
  - nearest:                 Create a regular grid from scattered points using nearest neighbor interpolation.
  - range:                   Create a regular grid from scattered points using the difference between the minimum and maximum values in the search ellipse.
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p>This program creates a regular grid (raster) from the scattered data read from a vector dataset. Input data will be interpolated to fill grid nodes with values, you can choose from various interpolation methods.</p>
<p>It is possible to set the <i>GDAL_NUM_THREADS</i> configuration option to parallelize the processing. The value to specify is the number of worker threads, or <b>ALL_CPUS</b> to use all the cores/CPUs of the computer.</p>
<p>Since GDAL 3.12, this algorithm can be part of a <i>gdal pipeline</i>.</p> <h2>OPTIONS COMMON TO ALL ALGORITHMS</h2> <h3>Standard options</h3> <dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep + | sort</b></dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>-l, --layer, --layer-name &lt;LAYER-NAME&gt;</b></dt> 
<dd>Indicates the layer(s) from the datasource that will be used for input features. May be specified multiple times</dd>
</dl><dl> 
<dt><b>--sql &lt;SQL&gt;|@&lt;filename&gt;</b></dt> 
<dd>An SQL statement to be evaluated against the datasource to produce a virtual layer of features to be burned in. The @filename syntax can be used to indicate that the content is in the pointed filename.</dd>
</dl><dl> 
<dt><b>--extent &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents. The values must be expressed in georeferenced units. If not specified, the extent of the output file will be the extent of the vector layers.</dd>
</dl><dl> 
<dt><b>--resolution &lt;xres&gt;,&lt;yres&gt;</b></dt> 
<dd>Set target resolution. The values must be expressed in georeferenced units. Both must be positive values. Note that <i>--resolution</i> cannot be used with <i>--size</i>.</dd>
</dl><dl> 
<dt><b>--size &lt;xsize&gt;,&lt;ysize&gt;</b></dt> 
<dd>Set output file size in pixels and lines. Note that <i>--size</i> cannot be used with <i>--resolution</i>.</dd>
</dl><dl> 
<dt><b>--ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;</b></dt> 
<dd>Force the output bands to be of the indicated data type. Defaults to <b>Float64</b>.</dd>
</dl><dl> 
<dt><b>--crs &lt;CRS&gt;</b></dt> 
<dd>Override the projection for the output file. If not specified, the projection of the input vector file will be used if available. When using this option, no reprojection of features from the CRS of the input vector to the specified CRS of the output raster, so use only this option to correct an invalid source CRS. The <b>&lt;CRS&gt;</b> may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT.</dd>
</dl><dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Select only points contained within the specified bounding box.</dd>
</dl><dl> 
<dt><b>--zfield &lt;field_name&gt;</b></dt> 
<dd>Identifies an attribute field on the features to be used to get a Z value from. This value overrides the Z value read from the feature geometry record (naturally, if you have a Z value in the geometry, otherwise you have no choice and should specify a field name containing a Z value).</dd>
</dl><dl> 
<dt><b>--zincrease &lt;increase_value&gt;</b></dt> 
<dd>Addition to the attribute field on the features to be used to get a Z value from. The addition should be the same unit as the Z value. The result value will be Z value + Z increase value. The default value is 0.</dd>
</dl><dl> 
<dt><b>--zmultiply &lt;multiply_value&gt;</b></dt> 
<dd>This is multiplication ratio for the Z field. This can be used for a shift from e.g. feet to meters or from elevation to depth. The result value will be (Z value + Z increase value) * Z multiply value. The default value is 1.</dd>
</dl><h3>Advanced options</h3> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><h2>INVDIST ALGORITHM</h2>
<p>Interpolation using an inverse distance to a power.</p>
<p>When <i>--min-points-per-quadrant</i> or <i>--max-points-per-quadrant</i> is specified, the actual algorithm used is &quot;invdistnn&quot;.</p> <h3>Options</h3> <dl> 
<dt><b>--power &lt;val&gt;</b></dt> 
<dd>Weighting power (default 2.0).</dd>
</dl><dl> 
<dt><b>--smoothing &lt;val&gt;</b></dt> 
<dd>Smoothing parameter (default 0.0).</dd>
</dl><dl> 
<dt><b>--radius &lt;val&gt;</b></dt> 
<dd>Set first and second radius (mutually exclusive with <i>--radius1</i> and <i>--radius2</i>. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius1 &lt;val&gt;</b></dt> 
<dd>The first radius (X axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius2 &lt;val&gt;</b></dt> 
<dd>The second radius (Y axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--angle &lt;val&gt;</b></dt> 
<dd>Angle of search ellipse rotation in degrees (counter clockwise, default is 0).</dd>
</dl><dl> 
<dt><b>--max-points &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use. Do not search for more points than this number. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--min-points &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use. If less points in the search ellipse than the specified value are found, the grid node considered empty and will be filled with the nodata value. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--max-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--min-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Nodata value to fill empty points (default is 0).</dd>
</dl><h2>INVDISTNN ALGORITHM</h2>
<p>Interpolation using an inverse distance to a power with nearest neighbor searching, ideal when <i>--max-points</i> is used.</p>
<p>When <i>--min-points-per-quadrant</i> or <i>--max-points-per-quadrant</i> is specified, the search will start with the closest point to the point being interpolated from the first quadrant, then the closest point to the point being interpolated from the second quadrant, etc. up to the 4th quadrant, and will continue with the next closest point in the first quadrant, etc. until <i>--max-points</i> and/or <i>--max-points-per-quadrant</i> thresholds are reached.</p> <h3>Required option</h3> <dl> 
<dt><b>--radius &lt;val&gt;</b></dt> 
<dd>Set search radius (mutually exclusive with <i>--radius1</i> and <i>--radius2</i>. Required.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>--power &lt;val&gt;</b></dt> 
<dd>Weighting power (default 2.0).</dd>
</dl><dl> 
<dt><b>--smoothing &lt;val&gt;</b></dt> 
<dd>Smoothing parameter (default 0.0).</dd>
</dl><dl> 
<dt><b>--max-points &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use. Do not search for more points than this number. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--min-points &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use. If less points in the search ellipse than the specified value are found, the grid node considered empty and will be filled with the nodata value. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--max-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--min-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Nodata value to fill empty points (default is 0).</dd>
</dl><h2>AVERAGE ALGORITHM</h2>
<p>Interpolation using a moving average algorithm.</p>
<p>When <i>--min-points-per-quadrant</i> or <i>--max-points-per-quadrant</i> is specified, the search will start with the closest point to the point being interpolated from the first quadrant, then the closest point to the point being interpolated from the second quadrant, etc. up to the 4th quadrant, and will continue with the next closest point in the first quadrant, etc. until <i>--max-points</i> and/or <i>--max-points-per-quadrant</i> thresholds are reached.</p> <h3>Options</h3> <dl> 
<dt><b>--radius &lt;val&gt;</b></dt> 
<dd>Set first and second radius (mutually exclusive with <i>--radius1</i> and <i>--radius2</i>. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius1 &lt;val&gt;</b></dt> 
<dd>The first radius (X axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius2 &lt;val&gt;</b></dt> 
<dd>The second radius (Y axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--angle &lt;val&gt;</b></dt> 
<dd>Angle of search ellipse rotation in degrees (counter clockwise, default is 0).</dd>
</dl><dl> 
<dt><b>--max-points &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use. Do not search for more points than this number. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--min-points &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use. If less points in the search ellipse than the specified value are found, the grid node considered empty and will be filled with the nodata value. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--max-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--min-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Nodata value to fill empty points (default is 0).</dd>
</dl><h2>NEAREST ALGORITHM</h2>
<p>Interpolation using nearest neighbor algorithm.</p> <h3>Options</h3> <dl> 
<dt><b>--radius &lt;val&gt;</b></dt> 
<dd>Set first and second radius (mutually exclusive with <i>--radius1</i> and <i>--radius2</i>. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius1 &lt;val&gt;</b></dt> 
<dd>The first radius (X axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius2 &lt;val&gt;</b></dt> 
<dd>The second radius (Y axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--angle &lt;val&gt;</b></dt> 
<dd>Angle of search ellipse rotation in degrees (counter clockwise, default is 0).</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Nodata value to fill empty points (default is 0).</dd>
</dl><h2>LINEAR ALGORITHM</h2>
<p>Linear interpolation by computing a Delaunay triangulation of the point cloud, finding in which triangle of the triangulation the point is, and by doing linear interpolation from its barycentric coordinates within the triangle. If the point is not in any triangle, depending on the radius, the algorithm will use the value of the nearest point or the nodata value.</p> <h3>Options</h3> <dl> 
<dt><b>--radius &lt;val&gt;</b></dt> 
<dd>In case the point to be interpolated does not fit into a triangle of the Delaunay triangulation, use that maximum distance to search a nearest neighbour, or use nodata otherwise. If unset, the search distance is infinite. If set to 0, nodata value will be always used.</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Nodata value to fill empty points (default is 0).</dd>
</dl><h2>DATA METRICS ALGORITHMS</h2>
<p>Besides the interpolation functionality <b>gdal vector grid</b> can be used to compute some data metrics using the specified window and output grid geometry. These metrics are:</p> <ul> <li><b>minimum</b>: Minimum value found in grid node search ellipse.</li> <li><b>maximum</b>: Maximum value found in grid node search ellipse.</li> <li><b>range</b>: A difference between the minimum and maximum values found in grid node search ellipse.</li> <li><b>count</b>: A number of data points found in grid node search ellipse.</li> <li><b>average-distance</b>: An average distance between the grid node (center of the search ellipse) and all of the data points found in grid node search ellipse.</li> <li><b>average-distance-points</b>: An average distance between the data points found in grid node search ellipse. The distance between each pair of points within ellipse is calculated and average of all distances is set as a grid node value.</li>
</ul><p>All the metrics have the same set of options:</p> <dl> 
<dt><b>--radius &lt;val&gt;</b></dt> 
<dd>Set first and second radius (mutually exclusive with <i>--radius1</i> and <i>--radius2</i>. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius1 &lt;val&gt;</b></dt> 
<dd>The first radius (X axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--radius2 &lt;val&gt;</b></dt> 
<dd>The second radius (Y axis if rotation angle is 0) of the search ellipse. By default, uses the whole point array.</dd>
</dl><dl> 
<dt><b>--angle &lt;val&gt;</b></dt> 
<dd>Angle of search ellipse rotation in degrees (counter clockwise, default is 0).</dd>
</dl><dl> 
<dt><b>--min-points &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use. If less points in the search ellipse than the specified value are found, the grid node considered empty and will be filled with the nodata value. This may only used if the search ellipse is set (both radii are non-zero). By default, no limitation.</dd>
</dl><dl> 
<dt><b>--max-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Maximum number of data points to use per quadrant. By default, no limitation. When specified, the algorithm will only take into account up to max_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--min-points-per-quadrant &lt;val&gt;</b></dt> 
<dd>Minimum number of data points to use per quadrant. By default, no limitation. If that number is not reached, the point being interpolated will be set with the nodata value. When specified, the algorithm will collect at least min_points_per_quadrant points for each of the right-top, left-top, right-bottom and right-top quadrant relative to the point being interpolated.</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Nodata value to fill empty points (default is 0).</dd>
</dl><p>When <i>--min-points-per-quadrant</i> or <i>--max-points-per-quadrant</i> is specified, the search will start with the closest point to the point being interpolated from the first quadrant, then the closest point to the point being interpolated from the second quadrant, etc. up to the 4th quadrant, and will continue with the next closest point in the first quadrant, etc. until <i>--max-points</i> and/or <i>--max-points-per-quadrant</i> thresholds are reached.</p> <h2>READING COMMA SEPARATED VALUES</h2>
<p>Often you have a text file with a list of comma separated XYZ values to work with (so called CSV file). You can easily use that kind of data source in <b>gdal vector grid</b>. All you need is to create a virtual dataset header (VRT) for your CSV file and use it as an input datasource for <b>gdal vector grid</b>. You can find details on the VRT format on the <i>VRT -- OGR Virtual Format</i> description page.</p>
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
<pre>gdal vector grid invdist dem.vrt demv.tif
</pre>
<p>Or, if we do not wish to use a VRT file:</p> 
<pre>gdal vector grid invdist -l dem -oo X_POSSIBLE_NAMES=Easting \
-oo Y_POSSIBLE_NAMES=Northing --zfield=Elevation dem.csv dem.tif
</pre>
<p>If your CSV file does not contain column headers then it can be handled in the VRT file in the following way:</p> 
<pre>&lt;GeometryField encoding=&quot;PointFromColumns&quot; x=&quot;field_1&quot; y=&quot;field_2&quot; z=&quot;field_3&quot;/&gt;
</pre>
<p>The <i>Comma Separated Value (.csv)</i> description page contains details on CSV format supported by GDAL.</p>
<p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create a raster from a VRT datasource using inverse distance to a power</h3> 
<pre>gdal vector grid invdist --power=2.0 --smoothing=1.0 --extent=85000,894000,89000,890000 \
    --size=400,400 -l dem dem.vrt dem.tif
</pre>
<p>This example creates a raster TIFF file from the VRT datasource described in <i>Reading comma separated values</i> section using the inverse distance to a power method. Values to interpolate will be read from Z value of geometry record.</p> <h3>Example 2: Read values to interpolate from an attribute field</h3> 
<pre>gdal vector grid invdist --zfield=Elevation --config GDAL_NUM_THREADS ALL_CPUS \
    --power=2.0 --smoothing=1.0 --extent=85000,894000,89000,890000 \
    --size=400,400 -l dem dem.vrt dem.tif
</pre>
<p>This command does the same thing as the previous one, but reads values to interpolate from the attribute field specified with <i>--zfield</i> option instead of geometry record. So in this case X and Y coordinates are being taken from geometry and Z is being taken from the <i>&quot;Elevation&quot;</i> field. The <i>GDAL_NUM_THREADS</i> is also set to parallelize the computation.</p> <h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
