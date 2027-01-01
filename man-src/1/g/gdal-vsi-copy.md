---
title: "gdal-vsi-copy(1)"
name: "gdal-vsi-copy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi-copy/"
description: "gdal-vsi-copy – Copy files located on GDAL Virtual System Interface (VSI)"
---

<p>gdal-vsi-copy – Copy files located on GDAL Virtual System Interface (VSI)</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi copy [OPTIONS] &lt;SOURCE&gt; &lt;DESTINATION&gt;
Copy files located on GDAL Virtual System Interface (VSI).
Positional arguments:
  --source &lt;SOURCE&gt;            Source file or directory name [required]
  --destination &lt;DESTINATION&gt;  Destination file or directory name [required]
Common Options:
  -h, --help                   Display help message and exit
  --json-usage                 Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;       Configuration option [may be repeated]
  -q, --quiet                  Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -r, --recursive              Copy subdirectories recursively
  --skip-errors                Skip errors</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vsi copy</b> copy files and directories located on <i>GDAL Virtual File Systems (compressed, network hosted, etc...): /vsimem, /vsizip, /vsitar, /vsicurl, ...</i>.</p>
<p>It can copy files and directories between different virtual file systems.</p>
<p>This is the equivalent of the UNIX <b>cp</b> command, and <b>gdal vsi cp</b> is an alias for <b>gdal vsi copy</b>.</p> <h3>Options</h3> <dl> 
<dt><b>-r, --recursive</b></dt> 
<dd>Copy directories recursively.</dd>
</dl><dl> 
<dt><b>--skip-errors</b></dt> 
<dd>Skip errors that occur while while copying.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Copy recursively files from /vsis3/bucket/my_dir to local directory, creating a my_dir directory if it does not exist.</h3> 
<pre>$ gdal vsi copy -r /vsis3/bucket/my_dir .
</pre>
<h3>Example 2: Copy recursively files from /vsis3/bucket/my_dir to local directory, without creating a my_dir directory, without progress bar</h3> 
<pre>$ gdal vsi copy --quiet -r /vsis3/bucket/my_dir/* .
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
