---
title: "gdal-vector-sql(1)"
name: "gdal-vector-sql"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-sql/"
description: "gdal-vector-sql – Apply SQL statement(s) to a dataset"
---

<p>gdal-vector-sql – Apply SQL statement(s) to a dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector sql [OPTIONS] &lt;INPUT&gt; [&lt;OUTPUT&gt;]
Apply SQL statement(s) to a dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;                       Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [not available in pipelines]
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
  --skip-errors                                        Skip errors when writing features [not available in pipelines]
  --sql &lt;statement&gt;|@&lt;filename&gt;                        SQL statement(s) [may be repeated] [required]
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name(s) [may be repeated]
  --dialect &lt;DIALECT&gt;                                  SQL dialect (e.g. OGRSQL, SQLITE)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector sql</b> returns one or several layers evaluated from SQL statements.</p>
<p>Starting with GDAL 3.12, when using <i>--update</i>, and without an output dataset specified, this can be used to execute statements that modify the input dataset, such as UPDATE, DELETE, etc.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Output SQL layer name(s). If not specified, a generic layer name such as &quot;SELECT&quot; may be generated. <p>Must be specified as many times as there are SQL statements, either as several --output-layer arguments, or a single one with the layer names combined with comma.</p> </dd>
</dl><dl> 
<dt><b>--quiet</b></dt> 
<dd>Added in version 3.12.  <p>Silence potential information messages.</p> </dd>
</dl><dl> 
<dt><b>--sql &lt;sql_statement&gt;|@&lt;filename&gt;</b></dt> 
<dd>SQL statement to execute that returns a table/layer (typically a SELECT statement). <p>Can be repeated to generated multiple output layers (repeating --sql &lt;value&gt; for each output layer)</p> </dd>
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
<h2>STANDARD OPTIONS</h2> <dl> 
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
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress bar and some warning messages.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Generate a GeoPackage file with a layer sorted by descending population</h3> 
<pre>$ gdal vector sql in.gpkg out.gpkg --output-layer country_sorted_by_pop --sql=&quot;SELECT * FROM country ORDER BY pop DESC&quot;
</pre>
<h3>Example 2: Generate a GeoPackage file with 2 SQL result layers</h3> 
<pre>$ gdal vector sql in.gpkg out.gpkg --output-layer=beginning,end --sql=&quot;SELECT * FROM my_layer LIMIT 100&quot; --sql=&quot;SELECT * FROM my_layer OFFSET 100000 LIMIT 100&quot;
</pre>
<h3>Example 3: Modify in-place a GeoPackage dataset</h3> 
<pre>$ gdal vector sql --update my.gpkg --sql &quot;DELETE FROM countries WHERE pop &gt; 1e6&quot;
</pre>
<h3>Example 4: Add a new field to an existing layer of a GeoPackage</h3> 
<pre>$ gdal vector sql --update my.gpkg --sql &quot;ALTER TABLE countries ADD COLUMN abbrev STRING(10)&quot;
</pre>
<h3>Example 5: Append to an existing layer of a GeoPackage file</h3> 
<pre>$ gdal vector pipeline read europe.gpkg ! \
                       sql --sql &quot;SELECT * FROM country WHERE pop &gt; 1e6&quot; ! \
                       write --append --output-layer-name=world world.gpkg
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
