---
title: "gdal-vector-rename-layer(1)"
name: "gdal-vector-rename-layer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-rename-layer/"
description: "gdal-vector-rename-layer – Rename layer(s) of a vector dataset"
---

<p>gdal-vector-rename-layer – Rename layer(s) of a vector dataset</p>
<p>Added in version 3.13.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector rename-layer [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Rename layer(s) of a vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
                                                       Mutually exclusive with --upsert
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name
  --skip-errors                                        Skip errors when writing features [not available in pipelines]
  -l, --input-layer &lt;INPUT-LAYER&gt;                      Input layer name
  --ascii                                              Force names to ASCII character
  --lower-case                                         Force names to lower case (only on ASCII characters)
  --filename-compatible                                Force names to be usable as filenames
  --reserved-characters &lt;RESERVED-CHARACTERS&gt;          Reserved character(s) to be removed
  --replacement-character &lt;REPLACEMENT-CHARACTER&gt;      Replacement character when ASCII conversion not possible
  --max-length &lt;MAX-LENGTH&gt;                            Maximum length of layer names
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector rename-layer</b> can be used to rename layer(s).</p>
<p>It has two modes:</p> <ul> <li>one where the user renames a single layer to a given name with <i>--output-layer</i>, combined with <i>--input-layer</i> if there are more than one layer.</li> <li>another one where the user may force various operations to alter the layer names:</li>
</ul> <ul> <li>Force characters to ASCII: <i>--ascii</i></li> <li>Force characters to lower case: <i>--lower-case</i></li> <li>Force compatibility with file names: <i>--filename-compatible</i></li> <li>Remove or replace characters from a list of reserved characters: <i>--reserved-characters</i></li> <li>Truncate to a maximum number of characters: <i>--max-length</i></li>
</ul>
<p>For <i>--filename-compatible</i> and <i>--reserved-characters</i>, incompatible characters are removed, unless <i>--replacement-character</i> is specified.</p>
<p>In this mode, uniqueness of layer names is also attempted by appending <b>_{N}</b> where NN is a sequence number. Uniqueness may not be achieved if <i>--max-length</i> is set to a too low value.</p><p>This subcommand is also available as a potential step of <i>gdal vector pipeline</i></p> <h2>PROGRAM SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Name of input layer. To be used together with <i>--output-layer</i></dd>
</dl><dl> 
<dt><b>--output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Name of output layer. If there are several input layers, <i>--output-layer</i> must also be specified.</dd>
</dl><dl> 
<dt><b>--ascii</b></dt> 
<dd>Force characters to ASCII. Currently only accented characters characters in <i>Latin 1 Supplement</i> and <i>Latin Extended A</i> character set have a sensible ASCII replacement. Other non-ASCII characters will be removed or replaced by the replacement character specified with <i>--replacement-character</i></dd>
</dl><dl> 
<dt><b>--lower-case</b></dt> 
<dd>Force characters to lower-case. Currently only ASCII upper case characters are replaced. This option is applied after <i>--ascii</i>, if the later is specified.</dd>
</dl><dl> 
<dt><b>--filename-compatible</b></dt> 
<dd>Force layer names to be compatible of file names for Linux, Windows or MacOS, independently from the operating system on which this command is run.</dd>
</dl><dl> 
<dt><b>--reserved-characters &lt;RESERVED-CHARACTERS&gt;</b></dt> 
<dd>Reserved character(s) to remove or replace with the replacement character specified with <i>--replacement-character</i></dd>
</dl><dl> 
<dt><b>--replacement-character &lt;REPLACEMENT-CHARACTER&gt;</b></dt> 
<dd>Replacement character when ASCII conversion is not possible or to substitute to reserved characters.</dd>
</dl><dl> 
<dt><b>--max-length &lt;MAX-LENGTH&gt;</b></dt> 
<dd>Truncate to a maximum number of characters</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Rename a given layer to a user selected name.</h3> 
<pre>$ gdal vector rename-layer input.gpkg output.gpkg --input-layer &quot;name with space&quot; --output-layer &quot;without_space&quot;
</pre>
<h3>Example 2: Force layer names to ASCII, lower case, without space character and to be filename compatible.</h3> 
<pre>$ gdal vector rename-layer input.gpkg output_shp_directory --output-format &quot;ESRI Shapefile&quot; --ascii --lower-case --filename-compatible --reserved-characters &quot; &quot;
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
