---
title: "gdal(1)"
name: "gdal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal/"
description: "gdal – Main gdal entry point"
---

<p>gdal – Main gdal entry point</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal &lt;COMMAND&gt; [OPTIONS]
where &lt;COMMAND&gt; is one of:
  - convert:  Convert a dataset (shortcut for 'gdal raster convert' or 'gdal vector convert').
  - dataset:  Commands to manage datasets.
  - driver:   Command for driver specific operations.
  - info:     Return information on a dataset (shortcut for 'gdal raster info' or 'gdal vector info').
  - mdim:     Multidimensional commands.
  - pipeline: Process a dataset applying several steps.
  - raster:   Raster commands.
  - vector:   Vector commands.
  - vsi:      GDAL Virtual System Interface (VSI) commands.
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
Options:
  --version               Display GDAL version and exit
  --drivers               Display driver list as JSON document
'gdal &lt;FILENAME&gt;' can also be used as a shortcut for 'gdal info &lt;FILENAME&gt;'.
And 'gdal read &lt;FILENAME&gt; ! ...' as a shortcut for 'gdal pipeline &lt;FILENAME&gt; ! ...'.</code></pre><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Display the GDAL version</h3> 
<pre>$ gdal --version
GDAL 3.13.3 &quot;Iowa City&quot;, released 2026/08/13 (debug build)
</pre>
<h3>Example 2: Getting information on the file utm.tif (with JSON output)</h3> 
<pre>$ gdal info utm.tif
</pre>
<h3>Example 3: Converting file utm.tif to GeoPackage raster</h3> 
<pre>$ gdal convert utm.tif utm.gpkg
</pre>
<h3>Example 4: Getting information on all available commands and subcommands as a JSON document.</h3> 
<pre>$ gdal --json-usage
</pre>
<h3>Example 5: Getting list of all formats supported by the current GDAL build, as text</h3> 
<pre>$ gdal --formats
</pre>
<h3>Example 6: Search for Parquet in the list of all formats using jq</h3>
<p>Bash</p> 
<pre>$ gdal --drivers | jq '.[] | select(.short_name == &quot;Parquet&quot;)'
</pre>
<p><br/>
PowerShell</p>
<pre>gdal --drivers | jq '.[] | select(.short_name == \&quot;Parquet\&quot;)'
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
