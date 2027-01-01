---
title: "gdal-vector-create(1)"
name: "gdal-vector-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-create/"
description: "gdal-vector-create – Create a vector dataset"
---

<p>gdal-vector-create – Create a vector dataset</p>
<p>Added in version 3.13.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector create [OPTIONS] &lt;OUTPUT&gt;
Create a vector dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
Options:
  -i, --like, --input &lt;TEMPLATE-DATASET&gt;               Input vector datasets [not available in pipelines]
                                                       Mutually exclusive with --schema, --field
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name(s) [may be repeated] [not available in pipelines]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name [not available in pipelines]
  --geometry-type &lt;GEOMETRY-TYPE&gt;                      Layer geometry type
  --geometry-field &lt;GEOMETRY-FIELD&gt;                    Name of the geometry field to create (if supported by the output format) (default: geom)
  --crs &lt;CRS&gt;                                          Set CRS
  --fid &lt;FID&gt;                                          FID column name
  --schema &lt;SCHEMA_JSON&gt;                               Read OGR_SCHEMA and populate field definitions from it
                                                       Mutually exclusive with --input, --field
  --field &lt;NAME&gt;:&lt;TYPE&gt;[(,&lt;WIDTH&gt;[,&lt;PRECISION&gt;])]&gt;     Add a field definition to the output layer [may be repeated]
                                                       Mutually exclusive with --input, --schema
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector create</b> creates one or more vector layers, creating the dataset if it doesn't exist or adding layers to an existing dataset if the underlying format supports it.</p>
<p>The layer fields, geometry type and coordinate reference system can be defined either by providing an existing dataset or an OGR_SCHEMA file/JSON as a template, or by explicitly specifying the various components.</p>
<p><b>gdal vector create</b> can be used as the first step of a pipeline.</p>
<p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Output layer name. <p>Only meaningful when creating a single layer dataset. It allows defining or overriding the name of the created layer.</p> </dd>
</dl><dl> 
<dt><b>-i, --like, --input &lt;TEMPLATE-DATASET&gt;</b></dt> 
<dd>Vector dataset to use as a template for the created dataset. <p>If the template dataset contains multiple layers and the destination format does not support multiple layers the program will exit with an error unless <i>--input-layer</i> is used to specify which single layer from the input dataset should be used as a template.</p> <p>Mutually exclusive with <i>--schema</i> and with <i>--field</i>, <i>--geometry-type</i>, <i>--geometry-field</i> and <i>--crs</i>.</p> </dd>
</dl><dl> 
<dt><b>--layer, --input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Layer(s) of the input dataset to use as a template for the created layer. <p>This option can be repeated multiple times to specify multiple layers.</p> <p>This option is only meaningful when <i>--like</i> or <i>--schema</i> are used with an input dataset containing multiple layers.</p> </dd>
</dl><dl> 
<dt><b>--schema &lt;OGR_SCHEMA&gt;</b></dt> 
<dd>File or JSON string containing the OGR_SCHEMA of the layer to create. <p>This can be a filename, a URL or JSON string conformant with the <i>ogr_fields_override.schema.json schema</i></p> <p>If the OGR_SCHEMA contains multiple layers and the destination format does not support multiple layers the program will exit with an error unless <i>--input-layer</i> is used to specify which single layer from the OGR_SCHEMA should be selected.</p> <p>Mutually exclusive with <i>--like</i> and with <i>--field</i>, <i>--geometry-type</i>, <i>--geometry-field</i> and <i>--crs</i>.</p> </dd>
</dl><dl> 
<dt><b>--crs &lt;CRS&gt;</b></dt> 
<dd>Defines the coordinate reference system of the created layer. <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p>Mutually exclusive with <i>--schema</i> and with <i>--like</i>.</p> </dd>
</dl><dl> 
<dt><b>--geometry-field &lt;GEOMETRY-FIELD&gt;</b></dt> 
<dd>Name of the geometry field to create (if supported by the output format) (default: geom).</dd>
</dl><dl> 
<dt><b>--geometry-type &lt;GEOMETRY-TYPE&gt;</b></dt> 
<dd>Defines the geometry type of the created layer. <p>Layer geometry type to be one of <b>GEOMETRY</b>, <b>POINT</b>, <b>LINESTRING</b>, <b>POLYGON</b>, <b>MULTIPOINT</b>, <b>MULTILINESTRING</b>, <b>MULTIPOLYGON</b>, <b>GEOMETRYCOLLECTION</b>, <b>CURVE</b>, <b>CIRCULARSTRING</b>, <b>COMPOUNDCURVE</b>, <b>SURFACE</b>, <b>CURVEPOLYGON</b>, <b>MULTICURVE</b>, <b>MULTISURFACE</b>, <b>POLYHEDRALSURFACE</b> or <b>TIN</b>. <b>Z</b>, <b>M</b> or <b>ZM</b> suffixes can be appended to the above values to indicate the dimensionality.</p> <p>Mutually exclusive with <i>--schema</i> and with <i>--like</i>.</p> </dd>
</dl><dl> 
<dt><b>--field &lt;NAME&gt;:&lt;TYPE&gt;[(,&lt;WIDTH&gt;[,&lt;PRECISION&gt;])]</b></dt> 
<dd>Defines a field to be created in the layer. <p>This option can be repeated multiple times to create multiple fields.</p> <p>The field type can be one of <b>INTEGER</b>, <b>INTEGER64</b>, <b>REAL</b>, <b>STRING</b>, <b>DATE</b>, <b>TIME</b>, <b>DATETIME</b>, <b>BINARY</b>, <b>INTEGERLIST</b>, <b>REALLIST</b>, <b>STRINGLIST</b>, <b>INTEGER64LIST</b>.</p> <p>The width and precision can be specified for <b>INTEGER</b>, <b>INTEGER64</b>, <b>REAL</b> and <b>STRING</b> field types. For example, <b>--field population:INTEGER(10,5)</b> or <b>--field name:STRING(255)</b></p> <p>Mutually exclusive with <i>--schema</i> and with <i>--like</i>.</p> </dd>
</dl><dl> 
<dt><b>--fid &lt;FID&gt;</b></dt> 
<dd>Defines the name of the Feature Identifier (FID) column, for drivers that support setting it (those which declare a <b>FID</b> layer creation option) <p>Mutually exclusive with <i>--schema</i> and with <i>--like</i>.</p> </dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create a POINT layer named names with a string field named name in a new vector dataset</h3> 
<pre>gdal vector create --geometry-type point  --crs EPSG:4326 --field name:string --output-layer names points.gpkg
</pre>
<h3>Example 2: Add a POINT layer named names2 with a string field named name to an existing vector dataset</h3> 
<pre>gdal vector create --update --geometry-type point --crs EPSG:4326 --field name:string --output-layer names2 points.gpkg
</pre>
<h3>Example 3: Create a new vector dataset with a layer named countries_new based on the layer countries of an existing dataset</h3> 
<pre>gdal vector create --like ../data/poly.gpkg --input-layer poly --output-layer areas_new areas.gpkg
</pre>
<h2>AUTHOR</h2>
<p>Alessandro Pasotti &lt;elpaso@itopen.it&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
