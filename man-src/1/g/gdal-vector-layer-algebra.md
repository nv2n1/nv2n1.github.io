---
title: "gdal-vector-layer-algebra(1)"
name: "gdal-vector-layer-algebra"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-layer-algebra/"
description: "gdal-vector-layer-algebra – Perform algebraic operation between 2 layers"
---

<p>gdal-vector-layer-algebra – Perform algebraic operation between 2 layers</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector layer-algebra [OPTIONS] &lt;OPERATION&gt; &lt;INPUT&gt; &lt;METHOD&gt; &lt;OUTPUT&gt;
Perform algebraic operation between 2 layers.
Positional arguments:
  --operation &lt;OPERATION&gt;                              Operation to perform. OPERATION=union|intersection|sym-difference|identity|update|clip|erase [required]
  -i, --input &lt;INPUT&gt;                                  Input vector dataset [required]
  --method &lt;METHOD&gt;                                    Method vector dataset [required]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
  --update                                             Whether to open existing dataset in update mode
  --overwrite-layer                                    Whether overwriting existing output layer is allowed
  --append                                             Whether appending to existing layer is allowed
  --input-layer &lt;INPUT-LAYER&gt;                          Input layer name
  --method-layer &lt;METHOD-LAYER&gt;                        Method layer name
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name
  --geometry-type &lt;GEOMETRY-TYPE&gt;                      Geometry type
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated]
  --input-prefix &lt;INPUT-PREFIX&gt;                        Prefix for fields corresponding to input layer
  --input-field &lt;INPUT-FIELD&gt;                          Input field(s) to add to output layer [may be repeated]
                                                       Mutually exclusive with --no-input-field, --all-input-field
  --no-input-field                                     Do not add any input field to output layer
                                                       Mutually exclusive with --input-field, --all-input-field
  --all-input-field                                    Add all input fields to output layer
                                                       Mutually exclusive with --input-field, --no-input-field
  --method-prefix &lt;METHOD-PREFIX&gt;                      Prefix for fields corresponding to method layer
  --method-field &lt;METHOD-FIELD&gt;                        Method field(s) to add to output layer [may be repeated]
                                                       Mutually exclusive with --no-method-field, --all-method-field
  --no-method-field                                    Do not add any method field to output layer
                                                       Mutually exclusive with --method-field, --all-method-field
  --all-method-field                                   Add all method fields to output layer
                                                       Mutually exclusive with --method-field, --no-method-field</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector layer-algebra</b> performs various vector layer algebraic operations. The command takes a vector input source and a method source and generates the output of the operation in the specified output file.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--geometry-type &lt;GEOMETRY-TYPE&gt;</b></dt> 
<dd>Change the geometry type to be one of <b>GEOMETRY</b>, <b>POINT</b>, <b>LINESTRING</b>, <b>POLYGON</b>, <b>MULTIPOINT</b>, <b>MULTILINESTRING</b>, <b>MULTIPOLYGON</b>, <b>GEOMETRYCOLLECTION</b>, <b>CURVE</b>, <b>CIRCULARSTRING</b>, <b>COMPOUNDCURVE</b>, <b>SURFACE</b>, <b>CURVEPOLYGON</b>, <b>MULTICURVE</b>, <b>MULTISURFACE</b>, <b>POLYHEDRALSURFACE</b> or <b>TIN</b>. <b>Z</b>, <b>M</b> or <b>ZM</b> suffixes can be appended to the above values to indicate the dimensionality.</dd>
</dl><dl> 
<dt><b>--input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Name of the input vector layer.</dd>
</dl><dl> 
<dt><b>--operation union|intersection|sym-difference|identity|update|clip|erase</b></dt> 
<dd>Select the operation to perform among:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>union</b></dd>
</dl> <p>A union is a set of features, which represent areas that are in either of the operand layers. The operation is symmetric, and input and method layers can be interchanged. [image]</p><dl> 
<dt>•</dt> 
<dd><b>intersection</b></dd>
</dl> <p>An intersection is a set of features, which represent the common areas of two layers. The operation is symmetric, and input and method layers can be interchanged. [image]</p><dl> 
<dt>•</dt> 
<dd><b>sym-difference</b></dd>
</dl> <p>A symmetric difference is a set of features, which represent areas that are in operand layers but which do not intersect. The operation is symmetric, and input and method layers can be interchanged. [image]</p><dl> 
<dt>•</dt> 
<dd><b>identity</b></dd>
</dl> <p>The identity method identifies features in the input layer with features in the method layer possibly splitting features into several features. By default the result layer has attributes from both operand layers. [image]</p><dl> 
<dt>•</dt> 
<dd><b>update</b></dd>
</dl> <p>The update method creates a layer, which add features into the input layer from the method layer possibly cutting features in the input layer. By default the result layer has attributes only from the input layer. [image]</p><dl> 
<dt>•</dt> 
<dd><b>clip</b></dd>
</dl> <p>The clip method creates a layer, which has features from the input layer clipped to the areas of the features in the method layer. By default the result layer has attributes of the input layer. [image]</p><dl> 
<dt>•</dt> 
<dd><b>erase</b></dd>
</dl> <p>The erase method creates a layer, which has features from the input layer whose areas are erased by the features in the method layer. By default the result layer has attributes of the input layer. [image]</p><dl> 
<dt><b>--method-layer &lt;METHOD-LAYER&gt;</b></dt> 
<dd>Name of the method vector layer.</dd>
</dl><h3>Advanced options</h3> <dl> 
<dt><b>--all-input-field</b></dt> 
<dd>Add all input fields to output layer. Mutually exclusive with <i>--input-field</i>, <i>--no-input-field</i>.</dd>
</dl><dl> 
<dt><b>--all-method-field</b></dt> 
<dd>Add all method fields to output layer. Mutually exclusive with <i>--method-field</i>, <i>--no-method-field</i>.</dd>
</dl><dl> 
<dt><b>--input-field &lt;INPUT-FIELD&gt;</b></dt> 
<dd>Input field(s) to add to output layer [may be repeated] Mutually exclusive with <i>--no-input-field</i>, <i>--all-input-field</i>.</dd>
</dl><dl> 
<dt><b>--input-prefix &lt;INPUT-PREFIX&gt;</b></dt> 
<dd>Prefix for fields corresponding to input layer. Defaults to <b>input_</b> if there are both input and method fields, otherwise empty string.</dd>
</dl><dl> 
<dt><b>--method-field &lt;METHOD-FIELD&gt;</b></dt> 
<dd>Input field(s) to add to output layer [may be repeated] Mutually exclusive with <i>--no-method-field</i>, <i>--all-method-field</i>.</dd>
</dl><dl> 
<dt><b>--method-prefix &lt;METHOD-PREFIX&gt;</b></dt> 
<dd>Prefix for fields corresponding to method layer. Defaults to <b>method_</b> if there are both input and method fields, otherwise empty string.</dd>
</dl><dl> 
<dt><b>--no-input-field</b></dt> 
<dd>Do not add any input field to output layer. Mutually exclusive with <i>--input-field</i>, <i>--all-input-field</i>.</dd>
</dl><dl> 
<dt><b>--no-method-field</b></dt> 
<dd>Do not add any method field to output layer. Mutually exclusive with <i>--method-field</i>, <i>--all-method-field</i>.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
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
<dt><b>--output-layer &lt;NAME&gt;</b></dt> 
<dd>Specifies the name of the layer to which features will be written. If not specified, output layer names will be the same as input layer names.</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--overwrite-layer</b></dt> 
<dd>Whether overwriting the existing output vector layer is allowed.</dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Performs a union between both input and method layers.</h3> 
<pre>$ gdal vector layer-algebra union input.shp method.shp output.shp
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
