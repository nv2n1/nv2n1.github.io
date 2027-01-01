---
title: "gdal-raster-footprint(1)"
name: "gdal-raster-footprint"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-footprint/"
description: "gdal-raster-footprint – Compute the footprint of a raster dataset"
---

<p>gdal-raster-footprint – Compute the footprint of a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster footprint [OPTIONS] &lt;INPUT&gt;... &lt;OUTPUT&gt;
Compute the footprint of a raster dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [may be repeated] [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name (default: footprint)
  -b, --band &lt;BAND&gt;                                    Input band(s) (1-based index) [may be repeated]
  --combine-bands &lt;COMBINE-BANDS&gt;                      Defines how the mask bands of the selected bands are combined to generate a single mask band, before being vectorized.. COMBINE-BANDS=union|intersection (default: union)
  --overview &lt;OVERVIEW&gt;                                Which overview level of source file must be used
                                                       Mutually exclusive with --input-nodata
  --input-nodata &lt;INPUT-NODATA&gt;                        Set nodata values for input bands. [1.. values]
                                                       Mutually exclusive with --overview
  --coordinate-system &lt;COORDINATE-SYSTEM&gt;              Target coordinate system. COORDINATE-SYSTEM=georeferenced|pixel
  --output-crs &lt;OUTPUT-CRS&gt;                            Output CRS
  --split-multipolygons                                Whether to split multipolygons as several features each with one single polygon
  --convex-hull                                        Whether to compute the convex hull of the footprint
  --densify-distance &lt;DENSIFY-DISTANCE&gt;                Maximum distance between 2 consecutive points of the output geometry.
  --simplify-tolerance &lt;SIMPLIFY-TOLERANCE&gt;            Tolerance used to merge consecutive points of the output geometry.
  --min-ring-area &lt;MIN-RING-AREA&gt;                      Minimum value for the area of a ring
  --max-points &lt;MAX-POINTS&gt;                            Maximum number of points of each output geometry (default: 100)
  --location-field &lt;LOCATION-FIELD&gt;                    Name of the field where the path of the input dataset will be stored. (default: location)
                                                       Mutually exclusive with --no-location-field
  --no-location-field                                  Disable creating a field with the path of the input dataset
                                                       Mutually exclusive with --location-field
  --absolute-path                                      Whether the path to the input dataset should be stored as an absolute path
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster footprint</b> computes the footprint of a raster file, taking into account nodata values (or more generally the mask band attached to the raster bands), and generating polygons/multipolygons corresponding to areas where pixels are valid, and write to an output vector file.</p>
<p>Since GDAL 3.12, this algorithm can be part of a <i>gdal pipeline</i>.</p>
<p>The <b>gdal raster clean-collar</b> utility may be run as a pre-processing step to generate proper mask bands.</p> <p>[image]</p><p>Example footprint calculated with default options of <b>gdal raster footprint</b>.</p>
<p>Post-vectorization geometric operations are applied in the following order:</p> <ul> <li>optional splitting (<i>--split-multipolygons</i>)</li> <li>optional densification (<i>--densify-distance</i>)</li> <li>optional reprojection (<i>--output-crs</i>)</li> <li>optional filtering by minimum ring area (<i>--min-ring-area</i>)</li> <li>optional application of convex hull (<i>--convex-hull</i>)</li> <li>optional simplification (<i>--simplify-tolerance</i>)</li> <li>limitation of number of points (<i>--max-points</i>)</li>
</ul><p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a in-memory temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--absolute-path</b></dt> 
<dd>Enables writing the absolute path of the input dataset. By default, the filename is written in the location field exactly as specified on the command line.</dd>
</dl><dl> 
<dt><b>-b, --band &lt;band&gt;</b></dt> 
<dd>Select an input &lt;band&gt; to be processed. Bands are numbered from 1. Multiple <i>-b</i> switches may be used to select a set of input bands. If not specified, all bands are taken into account. The way multiple bands are combined is controlled by <i>--combine-bands</i></dd>
</dl><dl> 
<dt><b>--combine-bands union|intersection</b></dt> 
<dd>Defines how the mask bands of the selected bands are combined to generate a single mask band, before being vectorized. The default value is <b>union</b>: that is a pixel is valid if it is valid at least for one of the selected bands. <b>intersection</b> means that a pixel is valid only if it is valid for all selected bands.</dd>
</dl><dl> 
<dt><b>--coordinate-system pixel|georeferenced</b></dt> 
<dd>Target coordinate system. By default if the input dataset is georeferenced, <b>georeferenced</b> is implied, that is the footprint geometry will be expressed as coordinates in the CRS of the raster (or the one specified with <i>--output-crs</i>). If specifying <b>pixel</b>, the coordinates of the footprint geometry are column and line indices.</dd>
</dl><dl> 
<dt><b>--convex-hull</b></dt> 
<dd>When specified, the convex hull of (multi)polygons is computed.</dd>
</dl><dl> 
<dt><b>--densify-distance &lt;value&gt;</b></dt> 
<dd>The specified value of this option is the maximum distance between 2 consecutive points of the output geometry. The unit of the distance is in pixels if <i>--coordinate-system</i> equals <b>pixel</b>, or otherwise in georeferenced units of the source raster. This option is applied before the reprojection implied by <i>--output-crs</i>.</dd>
</dl><dl> 
<dt><b>--input-nodata &lt;value&gt;</b></dt> 
<dd>Set nodata values for input bands (different values can be supplied for each band). If a single value is specified, it applies to all selected bands. If more than one value is supplied, there should be as many values as the number of selected bands, and all values should be quoted to keep them together as a single operating system argument. If the option is not specified, the intrinsic mask band of each selected bands will be used.</dd>
</dl><dl> 
<dt><b>--location-field &lt;field_name&gt;</b></dt> 
<dd>Specifies the name of the field in the resulting vector dataset where the path of the input dataset will be stored. The default field name is &quot;location&quot;. To prevent writing the path of the input dataset, use <i>--no-location-field</i></dd>
</dl><dl> 
<dt><b>--max-points &lt;value&gt;|unlimited</b></dt> 
<dd>Maximum number of points of each output geometry (not counting the closing point of each ring, which is always identical to the first point). The default value is 100. <b>unlimited</b> can be used to remove that limitation.</dd>
</dl><dl> 
<dt><b>--min-ring-area &lt;value&gt;</b></dt> 
<dd>Minimum value for the area of a ring The unit of the area is in square pixels if <i>--coordinate-system</i> equals <b>pixel</b>, or otherwise in georeferenced units of the target vector dataset. This option is applied after the reprojection implied by <i>--output-crs</i></dd>
</dl><dl> 
<dt><b>--no-location-field</b></dt> 
<dd>Turns off the writing of the path of the input dataset as a field in the output vector dataset.</dd>
</dl><dl> 
<dt><b>--output-crs &lt;CRS_DEF&gt;</b></dt> 
<dd>Target CRS of the output file. The &lt;CRS_DEF&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. Specifying this option implies <b>--coordinate-system=georeferenced</b>. The footprint is reprojected from the CRS of the source raster to the specified CRS.</dd>
</dl><dl> 
<dt><b>--output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Output layer name. Defaults to <b>footprint</b>.</dd>
</dl><dl> 
<dt><b>--overview &lt;index&gt;</b></dt> 
<dd>To specify which overview level of source file must be used, when overviews are available on the source raster. By default the full resolution level is used. The index is 0-based, that is 0 means the first overview level. This option is mutually exclusive with <i>--input-nodata</i>.</dd>
</dl><dl> 
<dt><b>--simplify-tolerance &lt;value&gt;</b></dt> 
<dd>The specified value of this option is the tolerance used to merge consecutive points of the output geometry using the <i>OGRGeometry::Simplify()</i> method. The unit of the distance is in pixels if <i>--coordinate-system</i> equals <b>pixel</b>, or otherwise in georeferenced units of the target vector dataset. This option is applied after the reprojection implied by <i>--output-crs</i>.</dd>
</dl><dl> 
<dt><b>--split-multipolygons</b></dt> 
<dd>When specified, multipolygons are split as several features each with one single polygon.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--lco, --layer-creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional layer creation options that can be used to control particulars about the layer created. For instance, the GeoPackage driver supports layer creation options to control the feature identifier or geometry column name, setting the identifier or description, etc. <p>May be repeated.</p> <p>The layer creation options available vary by format driver, and some simple formats have no layer creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that layer creation options are different from dataset creation options.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output vector format to use. Allowed values may be given by <b>gdal --formats | grep vector | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Write the footprint of a GeoTIFF file into a GeoJSON file.</h3> 
<pre>gdal raster footprint my_raster.tif footprint.geojson
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
