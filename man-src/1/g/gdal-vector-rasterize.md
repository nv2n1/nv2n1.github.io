---
title: "gdal-vector-rasterize(1)"
name: "gdal-vector-rasterize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-rasterize/"
description: "gdal-vector-rasterize – Burn vector geometries into a raster"
---

<p>gdal-vector-rasterize – Burn vector geometries into a raster</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector rasterize [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Burns vector geometries into a raster.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                      Input vector datasets [required]
  -o, --output &lt;OUTPUT&gt;                                    Output raster dataset [required]
Common Options:
  -h, --help                                               Display help message and exit
  --json-usage                                             Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                   Configuration option [may be repeated]
  -q, --quiet                                              Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;      Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                    Creation option [may be repeated]
  --overwrite                                              Whether overwriting existing output dataset is allowed
  -b, --band &lt;BAND&gt;                                        The band(s) to burn values into (1-based index) [may be repeated]
  --invert                                                 Invert the rasterization
  --all-touched                                            Enables the ALL_TOUCHED rasterization option
  --burn &lt;BURN&gt;                                            Burn value [may be repeated]
  -a, --attribute-name &lt;ATTRIBUTE-NAME&gt;                    Attribute name
  --3d                                                     Indicates that a burn value should be extracted from the Z values of the feature
  -l, --input-layer &lt;INPUT-LAYER&gt;                          Input layer name
                                                           Mutually exclusive with --sql
  --where &lt;WHERE&gt;                                          SQL where clause
  --sql &lt;SQL&gt;                                              SQL select statement
                                                           Mutually exclusive with --input-layer
  --dialect &lt;DIALECT&gt;                                      SQL dialect
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands
  --init &lt;INIT&gt;                                            Pre-initialize output bands with specified value [may be repeated]
  --crs &lt;CRS&gt;                                              Override the projection for the output file
  --transformer-option &lt;NAME&gt;=&lt;VALUE&gt;                      Set a transformer option suitable to pass to GDALCreateGenImgProjTransformer2 [may be repeated]
  --extent &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;                     Set the target georeferenced extent [4 values]
  --resolution &lt;xres&gt;,&lt;yres&gt;                               Set the target resolution [2 values]
                                                           Mutually exclusive with --size
  --tap, --target-aligned-pixels                           (target aligned pixels) Align the coordinates of the extent of the output file to the values of the resolution
                                                           Depends on --resolution
  --size &lt;xsize&gt;,&lt;ysize&gt;                                   Set the target size in pixels and lines [2 values]
                                                           Mutually exclusive with --resolution
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
  --optimization &lt;OPTIMIZATION&gt;                            Force the algorithm used (results are identical). OPTIMIZATION=AUTO|RASTER|VECTOR (default: AUTO)
  --add                                                    Add to existing raster
  --update                                                 Whether to open existing dataset in update mode
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector rasterize</b> burns vector geometries into a raster.</p>
<p>By default (unless <i>--update</i> or <i>--add</i>) is specified, a new raster is created with a specified resolution (<i>--resolution</i>) or size (<i>--size</i>). Pixel values will either be set to a constant (the value 1, or some other value specified with <i>--burn</i>), the Z value of feature geometries (with <i>--3d</i>), or the value of a field specified with <i>--attribute-name</i>.</p>
<p>The left figure illustrates the default rasterization behavior, where only pixels on the line render path are included.</p>
<p>The right figure shows the effect of <i>--all-touched</i>, where every pixel that touches the input polygons is included.</p>
<p>Since GDAL 3.12, this algorithm can be part of a <i>gdal pipeline</i>.</p>
<p>The following options are available:</p>
<p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--3d</b></dt> 
<dd>Indicates that a burn value should be extracted from the &quot;Z&quot; values of the feature. Works with points and lines (linear interpolation along each segment). For polygons, works properly only if they are flat (same Z value for all vertices).</dd>
</dl><dl> 
<dt><b>--add</b></dt> 
<dd>Instead of burning a new value, this adds the new value to the existing raster, implies <b>--update</b>. Suitable for heatmaps for instance.</dd>
</dl><dl> 
<dt><b>--all-touched</b></dt> 
<dd>Enables the ALL_TOUCHED rasterization option. <p><b>NOTE:</b></p> </dd>
</dl> <p>When this option is enabled, the order of the input features (lines or polygons) can affect the results. When two features touch each other, the last one (i.e. topmost) will determine the burned pixel value at the edge. You may wish to use the <i>--sql</i> option to reorder the features (ORDER BY) to achieve a more predictable result.</p><dl> 
<dt><b>-a, --attribute-name &lt;ATTRIBUTE-NAME&gt;</b></dt> 
<dd>Name of the attribute / field from which a burn value should be retrieved for each feature. GDAL will attempt to parse the field value as a number. If this is not successful, a value of zero will be written.</dd>
</dl><dl> 
<dt><b>--band, -b &lt;BAND&gt;</b></dt> 
<dd>The band(s) to burn values into. May be repeated.</dd>
</dl><dl> 
<dt><b>--burn &lt;BURN&gt;</b></dt> 
<dd>Burn value. May be repeated.</dd>
</dl><dl> 
<dt><b>--crs &lt;CRS&gt;</b></dt> 
<dd>Override the projection for the output file. If not specified, the projection of the input vector file will be used if available. When using this option, no reprojection of features from the CRS of the input vector to the specified CRS of the output raster, so use only this option to correct an invalid source CRS. The <b>&lt;CRS&gt;</b> may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT.</dd>
</dl><dl> 
<dt><b>--extent &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents. The values must be expressed in georeferenced units. If not specified, the extent of the output file will be the extent of the vector layers.</dd>
</dl><dl> 
<dt><b>--init &lt;INIT&gt;</b></dt> 
<dd>Pre-initialize output bands with specified value. May be repeated.</dd>
</dl><dl> 
<dt><b>-l, --input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Indicates the layer(s) from the datasource that will be used for input features. May be specified multiple times, but at least one layer name or a -sql option must be specified (not both).</dd>
</dl><dl> 
<dt><b>--invert</b></dt> 
<dd>Invert rasterization. Burn the fixed burn value, or the burn value associated with the first feature into all parts of the image not inside the provided polygon. <p><b>NOTE:</b></p> </dd>
</dl> <p>When the vector features contain a polygon nested within another polygon (like an island in a lake), GDAL must be built against GEOS to get correct results.</p><dl> 
<dt><b>--nodata &lt;NODATA&gt;</b></dt> 
<dd>Assign a specified nodata value to output bands.</dd>
</dl><dl> 
<dt><b>--optimization &lt;OPTIMIZATION&gt;</b></dt> 
<dd>Force the algorithm used (results are identical). The raster mode is used in most cases and optimise read/write operations. The vector mode is useful with a decent amount of input features and optimise the CPU use. That mode have to be used with tiled images to be efficient. The auto mode (the default) will chose the algorithm based on input and output properties.</dd>
</dl><dl> 
<dt><b>--ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;</b></dt> 
<dd>Force the output bands to be of the indicated data type. Defaults to <b>Float64</b>, unless the attribute field to burn is of type <b>Int64</b>, in which case <b>Int64</b> is used for the output raster data type if the output driver supports it.</dd>
</dl><dl> 
<dt><b>--resolution &lt;xres&gt;,&lt;yres&gt;</b></dt> 
<dd>Set target resolution. The values must be expressed in georeferenced units. Both must be positive values. Note that <i>--resolution</i> cannot be used with <i>--size</i>.</dd>
</dl><dl> 
<dt><b>--size &lt;xsize&gt;,&lt;ysize&gt;</b></dt> 
<dd>Set output file size in pixels and lines. Note that <i>--size</i> cannot be used with <i>--resolution</i>. If one of the two values is set to 0, it will be computed from the other value in order to preserve the aspect ratio of the extent.</dd>
</dl><dl> 
<dt><b>--sql &lt;SQL&gt;|@&lt;filename&gt;</b></dt> 
<dd>An SQL statement to be evaluated against the datasource to produce a virtual layer of features to be burned in. The @filename syntax can be used to indicate that the content is in the pointed filename.</dd>
</dl><dl> 
<dt><b>--dialect &lt;DIALECT&gt;</b></dt> 
<dd>SQL dialect. <p>By default the native SQL of an RDBMS is used when using <b>gdal vector sql</b>. If using <b>sql</b> as a step of <b>gdal vector pipeline</b>, this is only true if the step preceding <b>sql</b> is <b>read</b>, otherwise the <i>OGRSQL</i> dialect is used.</p> <p>If a datasource does not support SQL natively, the default is to use the <b>OGRSQL</b> dialect, which can also be specified with any data source.</p> <p>The <i>SQL SQLite dialect</i> dialect can be chosen with the <b>SQLITE</b> and <b>INDIRECT_SQLITE</b> dialect values, and this can be used with any data source. Overriding the default dialect may be beneficial because the capabilities of the SQL dialects vary.</p> <p>Supported dialects can be checked with <b>gdal --format</b>. For example:</p> </dd>
</dl> 
<pre>$ gdal --format &quot;PostgreSQL&quot;
[...]
Supported SQL dialects: NATIVE OGRSQL SQLITE
[...]
$ gdal --format &quot;ESRI Shapefile&quot;
[...]
Supported SQL dialects: OGRSQL SQLITE
[...]
</pre>
<dl> 
<dt><b>--tap, --target-aligned-pixels</b></dt> 
<dd>(target aligned pixels) Align the coordinates of the extent of the output file to the values of <i>--resolution</i>, such that the aligned extent includes the minimum extent. Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values. <i>--tap</i> requires <i>--resolution</i>.</dd>
</dl><dl> 
<dt><b>--transformer-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>set a transformer option suitable to pass to GDALCreateGenImgProjTransformer2(). This is used when converting geometries coordinates to target raster pixel space. For example this can be used to specify RPC related transformer options.</dd>
</dl><dl> 
<dt><b>--where &lt;WHERE&gt;</b></dt> 
<dd>An optional SQL WHERE style query expression to be applied to select features to burn in from the input layer(s).</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Burn a shapefile into a raster</h3> <p>The following would burn all polygons from <b>mask.shp</b> into the RGB TIFF file <b>work.tif</b> with the color red (RGB = 255,0,0).</p> 
<pre>gdal vector rasterize -b 1,2,3 --burn 255,0,0 -l mask mask.shp work.tif
</pre>
<h3>Example 2: The following would burn all &quot;class A&quot; buildings into the output elevation file, pulling the top elevation from the ROOF_H attribute.</h3>
<p>Burn a shapefile into a raster using a specific where condition to select features</p> 
<pre>gdal vector rasterize -a ROOF_H --where &quot;class='A'&quot; -l footprints footprints.shp city_dem.tif
</pre>
<h3>Example 3: The following would burn all polygons from footprint.shp into a new 1000x1000 rgb TIFF as the color red.</h3>
<p><b>NOTE:</b></p> <p><i>-b</i> is not used; the order of the <i>--burn</i> options determines the bands of the output raster.</p>
<pre>gdal vector rasterize --burn 255,0,0 --ot Byte --size 1000,1000 -l footprints footprints.shp mask.tif
</pre>
<h3>Example 4: Burn a shapefile into a raster using a specific where condition to select features, and restrict the extent to the one of selected features</h3> 
<pre>gdal pipeline read /vsizip/vsicurl/https://www2.census.gov/geo/tiger/TIGER2025/STATE/tl_2025_us_state.zip ! \
                filter --where  &quot;stusps = 'CA'&quot; --update-extent ! \
                rasterize  --burn 1 --size 1500,1500 --datatype Byte ! \
                write out.png --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Alessandro Pasotti &lt;elpaso@itopen.it&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
