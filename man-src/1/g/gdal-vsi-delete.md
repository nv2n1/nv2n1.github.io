---
title: "gdal-vsi-delete(1)"
name: "gdal-vsi-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi-delete/"
description: "gdal-vsi-delete – Delete files located on GDAL Virtual System Interface (VSI)"
---

<p>gdal-vsi-delete – Delete files located on GDAL Virtual System Interface (VSI)</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi delete [OPTIONS] &lt;FILENAME&gt;
Delete files located on GDAL Virtual System Interface (VSI).
Positional arguments:
  --filename &lt;FILENAME&gt;   File or directory name to delete [required]
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
Options:
  -r, -R, --recursive     Delete directories recursively</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vsi delete</b> delete files and directories located on <i>GDAL Virtual File Systems (compressed, network hosted, etc...): /vsimem, /vsizip, /vsitar, /vsicurl, ...</i>.</p>
<p>This is the equivalent of the UNIX <b>rm</b> command, and <b>gdal vsi rm</b> is an alias for <b>gdal vsi delete</b>.</p>
<p><b>WARNING:</b></p> <p>Be careful. This command cannot be undone. It can also act on the &quot;real&quot; file system.</p><h3>Options</h3> <dl> 
<dt><b>-r, -R, --recursive</b></dt> 
<dd>Delete directories recursively.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Delete recursively files from /vsis3/bucket/my_dir</h3> 
<pre>$ gdal vsi delete -r /vsis3/bucket/my_dir
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
