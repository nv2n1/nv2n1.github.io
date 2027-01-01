---
title: "gdal-vector-update(1)"
name: "gdal-vector-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-update/"
description: "gdal-vector-update – Update an existing vector dataset with an input vector dataset"
---

<p>gdal-vector-update – Update an existing vector dataset with an input vector dataset</p>
<p>Added in version 3.13.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector update [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Update an existing vector dataset with an input vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                              Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                            Output vector dataset [required]
Common Options:
  -h, --help                                       Display help message and exit
  --json-usage                                     Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                           Configuration option [may be repeated]
  -q, --quiet                                      Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --input-layer &lt;INPUT-LAYER&gt;                      Input layer name
  --output-layer &lt;OUTPUT-LAYER&gt;                    Output layer name
  --mode &lt;MODE&gt;                                    Set update mode. MODE=merge|update-only|append-only (default: merge)
  --key &lt;KEY&gt;                                      Field(s) used as a key to identify features [may be repeated]
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;              Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;  Output open options [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector update</b> can be used to update the features of an existing output vector dataset with the features of the input vector. It identifies matching features between input and output based on their feature ID by default, or based on the value of one or several columns forming a key, when using <i>--key</i>.</p>
<p>With the default <b>merge</b> mode, features found in both layers will be updated, and features only existing in the input layer will be created in the output layer.</p>
<p>The schemas of the input and output layers do not need to be identical (except on columns specified by <i>--key</i>), but they should use the same CRS for geometry columns, as no on-the-fly reprojection is done. If a column exists in the input layer but not in the output layer, it will not be created. And if a column exists in the output layer and not in the input layer, its content will not be updated.</p>
<p><b>gdal vector update</b> can be used as a step of a pipeline, with the input dataset being the output of the previous step.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Input layer name. Must be specified if the input dataset has several layers.</dd>
</dl><dl> 
<dt><b>--key &lt;KEY&gt;</b></dt> 
<dd>Field(s) used as a key to identify features. For multiple fields, specify <i>--key</i> multiple times.</dd>
</dl><dl> 
<dt><b>--mode merge|update-only|append-only</b></dt> 
<dd>Defines how updates are done. Default is <b>merge</b>. <p>When using the default <b>merge</b> mode, features found in both layers will be updated, and features only existing in the input layer will be created in the output layer.</p> <p>When using the <b>update-only</b> mode, features found in both layers will be updated, and features only found in the input layer will be ignored.</p> <p>When using the <b>append-only</b> mode, features found in both layers will <i>not</i> be updated, and features only found in the input layer will be created in the output layer.</p> </dd>
</dl><dl> 
<dt><b>--output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Output layer name. Must be specified if the output dataset has several layers.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--output-open-option, --output-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Dataset open option for output dataset (format specific).</p> <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Update existing out.gpkg with content of in.gpkg, using identifier as the key.</h3> 
<pre>$ gdal vector update --key identifier in.gpkg out.gpkg
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
