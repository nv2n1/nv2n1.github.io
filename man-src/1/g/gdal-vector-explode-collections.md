---
title: "gdal-vector-explode-collections(1)"
name: "gdal-vector-explode-collections"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-explode-collections/"
description: "gdal-vector-explode-collections – Explode geometries of type collection of a vector dataset"
---

<p>gdal-vector-explode-collections – Explode geometries of type collection of a vector dataset</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector explode-collections [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Explode geometries of type collection of a vector dataset.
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
  --geometry-type &lt;GEOMETRY-TYPE&gt;                      Geometry type
  --skip-on-type-mismatch                              Skip feature when change of feature geometry type failed
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector explode-collections</b> produces one feature for each geometry in any kind of geometry collection.</p>
<p>For example if a feature contains a geometry <b>MULTIPOINT(1 2,3 4)</b>, two corresponding target features will be generated: one with a geometry <b>POINT(1 2)</b> and another one with geometry <b>POINT(3 4)</b>. Note that collections are not recursively exploded, i.e. <b>GEOMETRYCOLLECTION(GEOMETRYCOLLECTION(POINT (1 2),POINT(3 4))</b> will be exploded as <b>GEOMETRYCOLLECTION(POINT (1 2),POINT(3 4))</b>.</p>
<p>It can also be used as a step of <i>gdal vector pipeline</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--geometry-type &lt;GEOMETRY-TYPE&gt;</b></dt> 
<dd>Change the geometry type of exploded geometries to be one of <b>GEOMETRY</b>, <b>POINT</b>, <b>LINESTRING</b>, <b>POLYGON</b>, <b>CIRCULARSTRING</b>, <b>COMPOUNDCURVE</b>, <b>CURVEPOLYGON</b>, <b>POLYHEDRALSURFACE</b> or <b>TIN</b>. <b>Z</b>, <b>M</b> or <b>ZM</b> suffixes can be appended to the above values to indicate the dimensionality. The presence of geometries that cannot be coerced to the specified type will cause an error, unless <i>--skip-on-type-mismatch</i> is specified.</dd>
</dl><dl> 
<dt><b>--skip-on-type-mismatch</b></dt> 
<dd>Do not generate output features when their target geometry type does not match the one specified by <i>--geometry-type</i>.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Only retain parts of geometry collections that are of type Point.</h3> 
<pre>$ gdal vector explode-collections --geometry-type=POINT --skip-on-type-mismatch in.gpkg points.shp --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
