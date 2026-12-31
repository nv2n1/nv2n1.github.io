---

title: "gdal_rasterize(1)"
name: "gdal_rasterize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_rasterize/"
description: "gdal_rasterize – Burns vector geometries into a raster."
---

<p>gdal_rasterize – Burns vector geometries into a raster.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal_rasterize [--help] [--long-usage] [--help-general]
                      [-b &lt;band&gt;]... [-i] [-at]
                      [[-burn &lt;value&gt;]...|[-a &lt;attribute_name&gt;]|[-3d]]
                      [-add]
                      [[-l &lt;layer_name&gt;]...|[-sql &lt;sql_statement&gt;]]
                      [-where &lt;expression&gt;] [-dialect &lt;sql_dialect&gt;]
                      [-a_nodata &lt;value&gt;] [-init &lt;value&gt;]... [-a_srs &lt;srs_def&gt;]
                      [-to &lt;NAME&gt;=&lt;VALUE&gt;]... [-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]
                      [[-tr &lt;xres&gt; &lt;yres&gt;]|[-ts &lt;width&gt; &lt;height&gt;]]
                      [-tap] [-optim AUTO|VECTOR|RASTER] [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
                      [-ot Byte|Int8|[U]Int{16|32|64}|CInt{16|32}|[C]Float{32|64}]
                      [-of &lt;output_format&gt;] [--quiet] [-oo &lt;NAME&gt;=&lt;VALUE&gt;]...
                      &lt;src_datasource&gt; &lt;dst_filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program burns vector geometries (points, lines, and polygons) into the raster band(s) of a raster image. Vectors are read from OGR supported vector formats. If the output raster already exists, the affected pixels are updated in-place.</p>
<p>On the fly reprojection of vector data to the coordinate system of the raster data is supported.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vector rasterize</i>.</p>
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
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>The band(s) to burn values into. Multiple -b arguments may be used to burn into a list of bands. The default is to burn into band 1. Not used when creating a new raster.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>Invert rasterization. Burn the fixed burn value, or the burn value associated with the first feature into all parts of the image <i>not</i> inside the provided polygon. <p><b>NOTE:</b></p> </dd>
</dl> <p>When the vector features contain a polygon nested within another polygon (like an island in a lake), GDAL must be built against GEOS to get correct results.</p><dl> 
<dt><b>-at</b></dt> 
<dd>Enables the ALL_TOUCHED rasterization option so that all pixels touched by lines or polygons will be updated, not just those on the line render path, or whose center point is within the polygon (behavior is unspecified when the polygon is just touching the pixel center). Defaults to disabled for normal rendering rules. <p><b>NOTE:</b></p> </dd>
</dl> <p>When this option is enabled, the order of the input features (lines or polygons) can affect the results. When two features touch each other, the last one (i.e. topmost) will determine the burned pixel value at the edge. You may wish to use the <i>-sql</i> option to reorder the features (ORDER BY) to achieve a more predictable result.</p><dl> 
<dt><b>-burn &lt;value&gt;</b></dt> 
<dd>A fixed value to burn into a band for all objects. A list of <i>-burn</i> options can be supplied, one per band being written to.</dd>
</dl><dl> 
<dt><b>-a &lt;attribute_name&gt;</b></dt> 
<dd>Identifies an attribute field on the features to be used for a burn-in value. The value will be burned into all output bands.</dd>
</dl><dl> 
<dt><b>-3d</b></dt> 
<dd>Indicates that a burn value should be extracted from the &quot;Z&quot; values of the feature. Works with points and lines (linear interpolation along each segment). For polygons, works properly only if they are flat (same Z value for all vertices).</dd>
</dl><dl> 
<dt><b>-add</b></dt> 
<dd>Instead of burning a new value, this adds the new value to the existing raster. Suitable for heatmaps for instance.</dd>
</dl><dl> 
<dt><b>-l &lt;layername&gt;</b></dt> 
<dd>Indicates the layer(s) from the datasource that will be used for input features. May be specified multiple times, but at least one layer name or a <i>-sql</i> option must be specified (not both).</dd>
</dl><dl> 
<dt><b>-where &lt;expression&gt;</b></dt> 
<dd>An optional SQL WHERE style query expression to be applied to select features to burn in from the input layer(s).</dd>
</dl><dl> 
<dt><b>-sql &lt;select_statement&gt;</b></dt> 
<dd>An SQL statement to be evaluated against the datasource to produce a virtual layer of features to be burned in. Starting with GDAL 3.7, the <b>@filename</b> syntax can be used to indicate that the content is in the pointed filename. <p><b>NOTE:</b></p> </dd>
</dl> <p>This option will be ignored if the <i>-l</i> option has been set as well.</p><dl> 
<dt><b>-dialect &lt;dialect&gt;</b></dt> 
<dd>SQL dialect. In some cases can be used to use (unoptimized) OGR SQL instead of the native SQL of an RDBMS by passing OGRSQL. The &quot;SQLITE&quot; dialect can also be used with any datasource.</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-a_nodata &lt;value&gt;</b></dt> 
<dd>Assign a specified nodata value to output bands.</dd>
</dl><dl> 
<dt><b>-init &lt;value&gt;</b></dt> 
<dd>Pre-initialize the output image bands with these values. However, it is not marked as the nodata value in the output file. If only one value is given, the same value is used in all the bands.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Override the projection for the output file. If not specified, the projection of the input vector file will be used if available. When using this option, no reprojection of features from the SRS of the input vector to the specified SRS of the output raster, so use only this option to correct an invalid source SRS. The &lt;srs_def&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT.</dd>
</dl><dl> 
<dt><b>-to &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>set a transformer option suitable to pass to <i>GDALCreateGenImgProjTransformer2()</i>. This is used when converting geometries coordinates to target raster pixel space. For example this can be used to specify RPC related transformer options.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents. The values must be expressed in georeferenced units. If not specified, the extent of the output file will be the extent of the vector layers.</dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt;</b></dt> 
<dd>Set target resolution. The values must be expressed in georeferenced units. Both must be positive values.</dd>
</dl><dl> 
<dt><b>-tap</b></dt> 
<dd>(target aligned pixels) Align the coordinates of the extent of the output file to the values of the <i>-tr</i>, such that the aligned extent includes the minimum extent. Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values.</dd>
</dl><dl> 
<dt><b>-ts &lt;width&gt; &lt;height&gt;</b></dt> 
<dd>Set output file size in pixels and lines. Note that <i>-ts</i> cannot be used with <i>-tr</i> If one of the two values is set to 0, it will be computed from the other value in order to preserve the aspect ratio.</dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output bands to be of the indicated data type. Defaults to <b>Float64</b>, unless the attribute field to burn is of type <b>Int64</b>, in which case <b>Int64</b> is used for the output raster data type if the output driver supports it.</dd>
</dl><dl> 
<dt><b>-optim {AUTO|VECTOR|RASTER}</b></dt> 
<dd>Force the algorithm used (results are identical). Raster mode is used in most cases and optimizes read/write operations. The vector mode is useful with a large amount of input features and optimizes CPU use, provided that the output image is tiled. Auto mode (the default) will choose the algorithm based on input and output properties.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.7.  <p>Source dataset open option (format specific)</p> </dd>
</dl><dl> 
<dt><b>&lt;src_datasource&gt;</b></dt> 
<dd>Any OGR supported readable datasource.</dd>
</dl><dl> 
<dt><b>&lt;dst_filename&gt;</b></dt> 
<dd>The GDAL supported output file. Must support update mode access. This file will be created if it does not already exist If the output raster already exists, the affected pixels are updated in-place.</dd>
</dl><p>The program creates a new target raster image when any of the <i>-of</i>, <i>-a_nodata</i>, <i>-init</i>, <i>-a_srs</i>, <i>-co</i>, <i>-te</i>, <i>-tr</i>, <i>-tap</i>, <i>-ts</i>, or <i>-ot</i> options are used. The resolution or size must be specified using the <i>-tr</i> or <i>-ts</i> option for all new rasters. The target raster will be overwritten if it already exists and any of these creation-related options are used.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALRasterize()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>The following would burn all polygons from <b>mask.shp</b> into the RGB TIFF file <b>work.tif</b> with the color red (RGB = 255,0,0).</p> 
<pre>gdal_rasterize -b 1 -b 2 -b 3 -burn 255 -burn 0 -burn 0 -l mask mask.shp work.tif
</pre>
<h3>Example 2</h3>
<p>The following would burn all &quot;class A&quot; buildings into the output elevation file, pulling the top elevation from the ROOF_H attribute.</p> 
<pre>gdal_rasterize -a ROOF_H -where &quot;class='A'&quot; -l footprints footprints.shp city_dem.tif
</pre>
<h3>Example 3</h3>
<p>The following would burn all polygons from <b>footprint.shp</b> into a new 1000x1000 rgb TIFF as the color red. Note that <i>-b</i> is not used; the order of the <i>-burn</i> options determines the bands of the output raster.</p> 
<pre>gdal_rasterize -burn 255 -burn 0 -burn 0 -ot Byte -ts 1000 1000 -l footprints footprints.shp mask.tif
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
