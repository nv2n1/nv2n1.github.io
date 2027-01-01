---
title: "gdal-vector-set-geom-type(1)"
name: "gdal-vector-set-geom-type"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-set-geom-type/"
description: "gdal-vector-set-geom-type – Modify the geometry type of a vector dataset"
---

<p>gdal-vector-set-geom-type – Modify the geometry type of a vector dataset</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector set-geom-type [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Modify the geometry type of a vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name(s) [may be repeated] [not available in pipelines]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
                                                       Mutually exclusive with --upsert
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name [not available in pipelines]
  --skip-errors                                        Skip errors when writing features [not available in pipelines]
  --active-layer &lt;ACTIVE-LAYER&gt;                        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;                  Geometry field name to which to restrict the processing (if not specified, all)
  --layer-only                                         Only modify the layer geometry type
                                                       Mutually exclusive with --feature-only
  --feature-only                                       Only modify the geometry type of features
                                                       Mutually exclusive with --layer-only
  --geometry-type &lt;GEOMETRY-TYPE&gt;                      Geometry type
  --multi                                              Force geometries to MULTI geometry types
                                                       Mutually exclusive with --single
  --single                                             Force geometries to non-MULTI geometry types
                                                       Mutually exclusive with --multi
  --linear                                             Convert curve geometries to linear types
                                                       Mutually exclusive with --curve
  --curve                                              Convert linear geometries to curve types
                                                       Mutually exclusive with --linear
  --dim &lt;DIM&gt;                                          Force geometries to the specified dimension. DIM=XY|XYZ|XYM|XYZM
  --skip                                               Skip feature when change of feature geometry type failed
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector set-geom-type</b> can be used to modify the geometry type of geometry fields at the layer and/or feature level.</p>
<p>It can also be used as a step of <i>gdal vector pipeline</i>.</p>
<p>The following groups of options can be combined together: - <i>--multi</i> / <i>--single</i> - <i>--linear</i> / <i>--curve</i> - <i>--dim</i></p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--curve</b></dt> 
<dd>Force geometries to curve geometry types. e.g. <b>LINESTRING</b> ==&gt; <b>COMPOUNDCURVE</b> or <b>POLYGON</b> ==&gt; <b>CURVEPOLYGON</b>. Points are kept unmodified. This option is mutually exclusive with <i>--linear</i>.</dd>
</dl><dl> 
<dt><b>--dim</b></dt> 
<dd>Force geometries to the specified dimension (XY, XYZ, XYM, or XYZM). If the input geometry lacks Z or M components, they will be set to 0. This option is mutually exclusive with <i>--geometry-type</i>.</dd>
</dl><dl> 
<dt><b>--feature-only</b></dt> 
<dd>Only modify the geometry type of features.</dd>
</dl><dl> 
<dt><b>--geometry-type &lt;GEOMETRY-TYPE&gt;</b></dt> 
<dd>Change the geometry type to be one of <b>GEOMETRY</b>, <b>POINT</b>, <b>LINESTRING</b>, <b>POLYGON</b>, <b>MULTIPOINT</b>, <b>MULTILINESTRING</b>, <b>MULTIPOLYGON</b>, <b>GEOMETRYCOLLECTION</b>, <b>CURVE</b>, <b>CIRCULARSTRING</b>, <b>COMPOUNDCURVE</b>, <b>SURFACE</b>, <b>CURVEPOLYGON</b>, <b>MULTICURVE</b>, <b>MULTISURFACE</b>, <b>POLYHEDRALSURFACE</b> or <b>TIN</b>. <b>Z</b>, <b>M</b> or <b>ZM</b> suffixes can be appended to the above values to indicate the dimensionality. <p>This option is mutually exclusive with <i>--multi</i>, <i>--single</i>, <i>--linear</i>, <i>--curve</i>, and <i>--dim</i>.</p> </dd>
</dl><dl> 
<dt><b>--layer-only</b></dt> 
<dd>Only modify the layer geometry type. A typical use case is if the layer geometry type is set to unknown and the user knows that the layer only contains geometry of a given type.</dd>
</dl><dl> 
<dt><b>--linear</b></dt> 
<dd>Force geometries to linear/non-curve geometry types, approximating arcs with linear segments. The linear approximation can be controlled with configuration options <i>OGR_ARC_STEPSIZE</i> and <i>OGR_ARC_MAX_GAP</i> (specified using <i>vector_common_options --config</i>). e.g. <b>COMPOUNDCURVE</b> ==&gt; <b>LINESTRING</b>. This option is mutually exclusive with <i>--curve</i>.</dd>
</dl><dl> 
<dt><b>--multi</b></dt> 
<dd>Force geometries to MULTI geometry types. e.g. <b>POINT</b> ==&gt; <b>MULTIPOINT</b>. This option is mutually exclusive with <i>--single</i>.</dd>
</dl><dl> 
<dt><b>--single</b></dt> 
<dd>Force geometries to non-MULTI geometry types. e.g. <b>MULTIPOINT</b> ==&gt; <b>POINT</b>. This option is mutually exclusive with <i>--multi</i>. MultiPoint or MultiLinestring with more than one component will be kept unmodified. MultiPolygon with more than one component will be merged into a (likely invalid according to OGC Simple Features rule) single polygon, merging all their rings.</dd>
</dl><dl> 
<dt><b>--skip</b></dt> 
<dd>Skip feature when change of feature geometry type failed (e.g. attempting to force a Point geometry type for a LineString geometry). Otherwise the source geometry will be kept unmodified (which may make it incompatible with the output layer if it does not support mix of geometry types). This option applies both when the target geometry type is defined with <i>--geometry-type</i>, or with any of <i>--multi</i>, <i>--single</i>, <i>--linear</i>, and <i>--curve</i>.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--active-geometry &lt;ACTIVE-GEOMETRY&gt;</b></dt> 
<dd>Set the active geometry field from its name. When it is specified, only the specified geometry field will be subject to the processing. Other geometry fields will be not modified. If this option is not specified, all geometry fields will be subject to the processing. This option can be combined together with <i>--active-layer</i>.</dd>
</dl><dl> 
<dt><b>--active-layer &lt;ACTIVE-LAYER&gt;</b></dt> 
<dd>Set the active layer. When it is specified, only the layer specified by its name will be subject to the processing. Other layers will be not modified. If this option is not specified, all layers will be subject to the processing.</dd>
</dl><dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Specifies the name of one or more layers to process. By default, all layers will be processed. To read and write all layers but only process a subset, use <i>--active-layer</i>.</dd>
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
<dt><b>--output-layer &lt;NAME&gt;</b></dt> 
<dd>Specifies the name of the layer to which features will be written. If not specified, output layer names will be the same as input layer names.</dd>
</dl><dl> 
<dt><b>--output-open-option, --output-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Dataset open option for output dataset (format specific).</p> <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--overwrite-layer</b></dt> 
<dd>Whether overwriting the existing output vector layer is allowed.</dd>
</dl><dl> 
<dt><b>--skip-errors</b></dt> 
<dd>Added in version 3.12.  <p>Whether failures to write feature(s) should be ignored. Note that this option sets the size of the transaction unit to one feature at a time, which may cause severe slowdown when inserting into databases.</p> </dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><dl> 
<dt><b>--upsert</b></dt> 
<dd>Added in version 3.12.  <p>Variant of <i>--append</i> where the <i>OGRLayer::UpsertFeature()</i> operation is used to insert or update features instead of appending with <i>OGRLayer::CreateFeature()</i>.</p> <p>This is currently implemented only in a few drivers: <i>GPKG -- GeoPackage vector</i>, <i>Elasticsearch: Geographically Encoded Objects for Elasticsearch</i> and <i>MongoDBv3</i> (drivers that implement upsert expose the <i>GDAL_DCAP_UPSERT</i> capability).</p> <p>The upsert operation uses the FID of the input feature, when it is set (and the FID column name is not the empty string), as the key to update existing features. It is crucial to make sure that the FID in the source and target layers are consistent.</p> <p>For the GPKG driver, it is also possible to upsert features whose FID is unset or non-significant (the <b>--unset-fid</b> option of <i>gdal vector edit</i> can be used to ignore the FID from the source feature), when there is a UNIQUE column that is not the integer primary key.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Convert a shapefile mixing polygons and multipolygons to a GeoPackage with multipolygons.</h3> 
<pre>$ gdal vector set-geom-type --geometry-type=MULTIPOLYGON in.shp out.gpkg --overwrite
</pre>
<h3>Example 2: Convert a GeoPackage with curve geometries to a Shapefile (that does not support them).</h3> 
<pre>$ gdal vector set-geom-type --linear in.gpkg out.shp --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
