---
title: "gdal-dataset-identify(1)"
name: "gdal-dataset-identify"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-dataset-identify/"
description: "gdal-dataset-identify – Identify driver opening dataset(s)"
---

<p>gdal-dataset-identify – Identify driver opening dataset(s)</p>
<p>Added in version 3.12.</p>

<p><b>gdal dataset identify</b> reports the name of drivers that can open one or several dataset(s).</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal dataset identify [OPTIONS] &lt;FILENAME&gt;
Identify driver opening dataset(s).
Positional arguments:
  --input, --filename &lt;FILENAME&gt;                       File or directory name [may be repeated] [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset (created by algorithm)
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  -l, --output-layer &lt;OUTPUT-LAYER&gt;                    Output layer name
  --overwrite                                          Whether overwriting existing output dataset is allowed
  -r, --recursive                                      Recursively scan files/folders for datasets
  --force-recursive                                    Recursively scan folders for datasets, forcing recursion in folders recognized as valid formats
  --detailed                                           Most detailed output. Reports the presence of georeferencing, if a GeoTIFF file is cloud optimized, etc.
  --report-failures                                    Report failures if file type is unidentified</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>--filename &lt;FILENAME&gt;</b></dt> 
<dd>Any file name or directory name. Required. May be repeated</dd>
</dl><dl> 
<dt><b>-o, --output &lt;OUTPUT&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Output vector dataset that will have at a minimum fields <b>filename</b> and <b>driver</b>, and if <i>--detailed</i> is specified, also <b>layout</b> (whose value can be for example <b>COG</b>), <b>file_list</b> (side-car files), <b>has_crs</b>, <b>has_geotransform</b> and <b>has_overview</b>.</p> <p>When this argument is not specified, the result report is emitted to the standard output stream, either as JSON or text (depending on <i>--output-format</i>), for command line execution, or in the <b>output-string</b> argument when used from the API.</p> <p>Note that this is not a positional argument, so the <b>-o</b> or <b>--output</b> switch must be explicitly used before specifying the name.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format json|text|&lt;OTHER-VECTOR-FORMAT&gt;</b></dt> 
<dd>Which output format to use. Default is JSON, or text when invoked from command line. <p>Since GDAL 3.13, other GDAL vector formats with creation capabilities can be used, in which case <i>--output</i> must be specified.</p> </dd>
</dl><dl> 
<dt><b>-r, --recursive</b></dt> 
<dd>Recursively scan files/folders for datasets.</dd>
</dl><dl> 
<dt><b>--force-recursive</b></dt> 
<dd>Recursively scan folders for datasets, forcing recursion in folders recognized as valid formats.</dd>
</dl><dl> 
<dt><b>--detailed</b></dt> 
<dd>Added in version 3.13.  <p>Increases the level of details in the output. Reports the presence of georeferencing, if a GeoTIFF file is cloud optimized, etc.</p> </dd>
</dl><dl> 
<dt><b>--report-failures</b></dt> 
<dd>Report failures if file type is unidentified.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Identifying a single file</h3> 
<pre>$ gdal dataset identify NE1_50M_SR_W.tif
NE1_50M_SR_W.tif: GTiff
</pre>
<h3>Example 2: Identifying a single file with JSON output</h3> 
<pre>$ gdal dataset identify --of=JSON NE1_50M_SR_W.tif
</pre>

<pre>[
   {
     &quot;name&quot;: &quot;NE1_50M_SR_W.tif&quot;,
     &quot;driver&quot;: &quot;GTiff&quot;
   }
]
</pre>
<h3>Example 3: Recursive mode will scan subfolders and report the data format</h3> 
<pre>$ gdal dataset identify -r 50m_raster/
NE1_50M_SR_W/ne1_50m.jpg: JPEG
NE1_50M_SR_W/ne1_50m.png: PNG
NE1_50M_SR_W/ne1_50m_20pct.tif: GTiff
NE1_50M_SR_W/ne1_50m_band1.tif: GTiff
NE1_50M_SR_W/ne1_50m_print.png: PNG
NE1_50M_SR_W/NE1_50M_SR_W.aux: HFA
NE1_50M_SR_W/NE1_50M_SR_W.tif: GTiff
NE1_50M_SR_W/ne1_50m_sub.tif: GTiff
NE1_50M_SR_W/ne1_50m_sub2.tif: GTiff
</pre>
<h3>Example 4: Recursively scans subfolders and reports detailed information into a CSV file</h3> 
<pre>$ gdal dataset identify --output out.csv --detailed -r 50m_raster/
</pre>
<h3>Example 5: Check if a GeoTIFF file is cloud optimized using --detailed</h3>
<p>The following returns driver, and image layout details: <b>GTiff, layout=COG, has CRS, has geotransform, has overview(s)</b></p> 
<pre>$ gdal dataset identify /vsicurl/https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/36/Q/WD/2020/7/S2A_36QWD_20200701_0_L2A/TCI.tif --detailed
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
