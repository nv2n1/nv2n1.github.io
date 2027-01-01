---
title: "gdal-mdim(1)"
name: "gdal-mdim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-mdim/"
description: "gdal-mdim – Entry point for multidimensional commands"
---

<p>gdal-mdim – Entry point for multidimensional commands</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal mdim &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - convert: Convert a multidimensional dataset.
  - info:    Return information on a multidimensional dataset.
  - mosaic:  Build a mosaic, either virtual (VRT) or materialized, from multidimensional datasets.
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
Options:
  --drivers               Display multidimensional driver list as JSON document</code></pre><h2>AVAILABLE SUB-COMMANDS</h2> <ul> <li><i>gdal mdim info</i></li> <li><i>gdal mdim convert</i></li> <li><i>gdal mdim mosaic</i></li>
</ul><h2>EXAMPLES</h2> <h3>Example 1: Getting information on the file temperatures.nc (with JSON output)</h3> 
<pre>$ gdal mdim info temperatures.nc
</pre>
<h3>Example 2: Converting file temperatures.nc to Zarr</h3> 
<pre>$ gdal mdim convert temperatures.nc temperatures.zarr
</pre>
<h3>Example 3: Getting the list of multidimensional drivers (with JSON output)</h3> 
<pre>$ gdal mdim --drivers
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
