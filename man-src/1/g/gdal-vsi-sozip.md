---
title: "gdal-vsi-sozip(1)"
name: "gdal-vsi-sozip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi-sozip/"
description: "gdal-vsi-sozip – SOZIP (Seek-Optimized ZIP) related commands."
---

<p>gdal-vsi-sozip – SOZIP (Seek-Optimized ZIP) related commands.</p>
<p>Added in version 3.11.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>gdal vsi sozip</b> utility can be used to:</p> <ul> <li>create a <i>SOZip (Seek-Optimized ZIP)</i> file</li> <li>append files to an existing ZIP/SOZip file</li> <li>list the contents of a ZIP/SOZip file</li> <li>validate a SOZip file</li> <li>convert an existing Zip file into a SOZip optimized one</li>
</ul><h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi sozip &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - create:   Create a Seek-optimized ZIP (SOZIP) file.
  - list:     List content of a ZIP file, with SOZIP related information.
  - optimize: Create a Seek-optimized ZIP (SOZIP) file from a regular ZIP file.
  - validate: Validate a ZIP file, possibly using SOZIP optimization.
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]</code></pre><h2>GDAL VSI SOZIP CREATE</h2> <h3>Description</h3>
<p>Adds one or several files to a new or existing zip file.</p> <h3>Synopsis</h3> 
<pre>Usage: gdal vsi sozip create [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Create a Seek-optimized ZIP (SOZIP) file.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                          Input filenames [may be repeated] [required]
  -o, --output &lt;OUTPUT&gt;                                        Output ZIP filename [required]
Common Options:
  -h, --help                                                   Display help message and exit
  --json-usage                                                 Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                       Configuration option [may be repeated]
  -q, --quiet                                                  Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --overwrite                                                  Whether overwriting existing output dataset is allowed
  -r, --recursive                                              Travels the directory structure of the specified directories recursively
  -j, --junk-paths, --no-paths                                 Store just the name of a saved file, and do not store directory names
  --enable-sozip &lt;ENABLE-SOZIP&gt;                                Whether to automatically/systematically/never apply the SOZIP optimization. ENABLE-SOZIP=auto|yes|no (default: auto)
  --sozip-chunk-size &lt;value in bytes or with K/M suffix&gt;       Chunk size for a seek-optimized file (default: 32768)
  --sozip-min-file-size &lt;value in bytes or with K/M/G suffix&gt;  Minimum file size to decide if a file should be seek-optimized (default: 1 MB)
  --content-type &lt;CONTENT-TYPE&gt;                                Store the Content-Type of the file being added.
</pre>
<h3>Options</h3> <dl> 
<dt><b>-i, --input &lt;INPUT&gt;</b></dt> 
<dd>Input filenames. Required. Several file names or directory names accepted.</dd>
</dl><dl> 
<dt><b>-o, --output &lt;OUTPUT&gt;</b></dt> 
<dd>Output ZIP filename. Required. Must have a <b>.zip</b> extension</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Whether overwriting existing output is allowed.</dd>
</dl><dl> 
<dt><b>-r, --recursive</b></dt> 
<dd>Travels the directory structure of the specified directories recursively.</dd>
</dl><dl> 
<dt><b>-j, --junk-paths, --no-paths</b></dt> 
<dd>Store just the name of a saved file (junk the path), and do not store directory names. By default, sozip will store the full path (relative to the current directory).</dd>
</dl><dl> 
<dt><b>--enable-sozip auto|yes|no</b></dt> 
<dd>In <b>auto</b> mode, a file is seek-optimized only if its size is above the value of <i>--sozip-min-file-size</i>. In <b>yes</b> mode, all input files will be seek-optimized. In <b>no</b> mode, no input files will be seek-optimized.</dd>
</dl><dl> 
<dt><b>--sozip-chunk-size &lt;value&gt;</b></dt> 
<dd>Chunk size for a seek-optimized file. Defaults to 32768 bytes. The value is specified in bytes, or <b>K</b> and <b>M</b> suffix (optionally preceded by a space) can be respectively used to specify a value in kilo-bytes or mega-bytes.</dd>
</dl><dl> 
<dt><b>--sozip-min-file-size &lt;value&gt;</b></dt> 
<dd>Minimum file size to decide if a file should be seek-optimized, in --enable-sozip=auto mode. Defaults to 1 MB byte. The value is specified in bytes, or <b>K</b>, <b>M</b> or <b>G</b> suffix (optionally preceded by a space) can be respectively used to specify a value in kilo-bytes, mega-bytes or giga-bytes.</dd>
</dl><dl> 
<dt><b>--content-type &lt;value&gt;</b></dt> 
<dd>Store the Content-Type for the file being added as a key-value pair in the extra field extension 'KV' (0x564b) dedicated to storing key-value pair metadata</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not output any informative message (only errors).</dd>
</dl><h3>Multithreading</h3>
<p>The <i>GDAL_NUM_THREADS</i> configuration option can be set to <b>ALL_CPUS</b> or a integer value to specify the number of threads to use for SOZip-compressed files. Defaults to <b>ALL_CPUS</b>.</p> <h3>Examples</h3> <h3>Example 1: Create a, potentially seek-optimized, ZIP file with the content of my.gpkg</h3> 
<pre>gdal vsi sozip create my.gpkg my.gpkg.zip
</pre>
<h3>Example 2: Create a, potentially seek-optimized, ZIP file from the content of a source directory:</h3> 
<pre>gdal vsi sozip create -r source_dir/ my.gpkg.zip
</pre>
<h2>GDAL VSI SOZIP OPTIMIZE</h2> <h3>Description</h3>
<p>Create a new zip file from the content of an existing one, possibly applying SOZip optimization when relevant.</p> <h3>Synopsis</h3> 
<pre>Usage: gdal vsi sozip optimize [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Create a Seek-optimized ZIP (SOZIP) file from a regular ZIP file.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                          Input ZIP filename [required]
  -o, --output &lt;OUTPUT&gt;                                        Output ZIP filename [required]
Common Options:
  -h, --help                                                   Display help message and exit
  --json-usage                                                 Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                       Configuration option [may be repeated]
  -q, --quiet                                                  Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --overwrite                                                  Whether overwriting existing output dataset is allowed
  --enable-sozip &lt;ENABLE-SOZIP&gt;                                Whether to automatically/systematically/never apply the SOZIP optimization. ENABLE-SOZIP=auto|yes|no (default: auto)
  --sozip-chunk-size &lt;value in bytes or with K/M suffix&gt;       Chunk size for a seek-optimized file (default: 32768)
  --sozip-min-file-size &lt;value in bytes or with K/M/G suffix&gt;  Minimum file size to decide if a file should be seek-optimized (default: 1 MB)
</pre>
<h3>Options</h3> <dl> 
<dt><b>-i, --input &lt;INPUT&gt;</b></dt> 
<dd>Input ZIP filename. Required.</dd>
</dl><dl> 
<dt><b>-o, --output &lt;OUTPUT&gt;</b></dt> 
<dd>Output ZIP filename. Required. Must have a <b>.zip</b> extension</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Whether overwriting existing output is allowed.</dd>
</dl><dl> 
<dt><b>--enable-sozip auto|yes|no</b></dt> 
<dd>In <b>auto</b> mode, a file is seek-optimized only if its size is above the value of <i>--sozip-chunk-size</i>. In <b>yes</b> mode, all input files will be seek-optimized. In <b>no</b> mode, no input files will be seek-optimized.</dd>
</dl><dl> 
<dt><b>--sozip-chunk-size &lt;value&gt;</b></dt> 
<dd>Chunk size for a seek-optimized file. Defaults to 32768 bytes. The value is specified in bytes, or K and M suffix can be respectively used to specify a value in kilo-bytes or mega-bytes.</dd>
</dl><dl> 
<dt><b>--sozip-min-file-size &lt;value&gt;</b></dt> 
<dd>Minimum file size to decide if a file should be seek-optimized, in --enable-sozip=auto mode. Defaults to 1 MB byte. The value is specified in bytes, or K, M or G suffix can be respectively used to specify a value in kilo-bytes, mega-bytes or giga-bytes.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not output any informative message (only errors).</dd>
</dl><h3>Multithreading</h3>
<p>The <i>GDAL_NUM_THREADS</i> configuration option can be set to <b>ALL_CPUS</b> or a integer value to specify the number of threads to use for SOZip-compressed files. Defaults to <b>ALL_CPUS</b>.</p> <h3>Examples</h3> <h3>Example 3: Create a, potentially seek-optimized, ZIP file sozip_optimized.zip from an existing ZIP file in.zip.</h3> 
<pre>gdal vsi sozip optimize in.zip sozip_optimized.zip
</pre>
<h2>GDAL VSI SOZIP LIST</h2> <h3>Description</h3>
<p>List the files contained in the zip file in an output similar to Info-ZIP <b>unzip</b> utility, but with the addition of a column indicating whether each file is seek-optimized.</p> <h3>Synopsis</h3> 
<pre>Usage: gdal vsi sozip list [OPTIONS] &lt;INPUT&gt;
List content of a ZIP file, with SOZIP related information.
Positional arguments:
  -i, --input &lt;INPUT&gt;     Input ZIP filename [required]
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
</pre>
<h3>Options</h3> <dl> 
<dt><b>-i, --input &lt;INPUT&gt;</b></dt> 
<dd>Input ZIP filename. Required.</dd>
</dl><h3>Examples</h3> <h3>Example 4: List contents of my.zip.</h3> 
<pre>gdal vsi sozip list my.zip
</pre>
<h2>GDAL VSI SOZIP VALIDATE</h2> <h3>Description</h3>
<p>Validates a SOZip file. Baseline ZIP validation is done in a light way, limited to being able to browse through ZIP records with the InfoZIP-based ZIP reader used by GDAL. But validation of the SOZip-specific aspects is done more thoroughly.</p> <h3>Synopsis</h3> 
<pre>Usage: gdal vsi sozip list [OPTIONS] &lt;INPUT&gt;
List content of a ZIP file, with SOZIP related information.
Positional arguments:
  -i, --input &lt;INPUT&gt;     Input ZIP filename [required]
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
</pre>
<h3>Options</h3> <dl> 
<dt><b>-i, --input &lt;INPUT&gt;</b></dt> 
<dd>Input ZIP filename. Required.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not output any informative message (only errors).</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Turn on verbose mode.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h3>Examples</h3> <h3>Example 5: Validate my.zip.</h3> 
<pre>gdal vsi sozip validate my.zip
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
