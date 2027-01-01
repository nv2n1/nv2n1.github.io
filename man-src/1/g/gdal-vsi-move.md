---
title: "gdal-vsi-move(1)"
name: "gdal-vsi-move"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi-move/"
description: "gdal-vsi-move – Move/rename a file/directory located on GDAL Virtual System Interface (VSI)"
---

<p>gdal-vsi-move – Move/rename a file/directory located on GDAL Virtual System Interface (VSI)</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi move [OPTIONS] &lt;SOURCE&gt; &lt;DESTINATION&gt;
Move/rename a file/directory located on GDAL Virtual System Interface (VSI).
Positional arguments:
  --source &lt;SOURCE&gt;            Source file or directory name [required]
  --destination &lt;DESTINATION&gt;  Destination file or directory name [required]
Common Options:
  -h, --help                   Display help message and exit
  --json-usage                 Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;       Configuration option [may be repeated]
  -q, --quiet                  Quiet mode (no progress bar or warning message) [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vsi move</b> move files and directories located on <i>GDAL Virtual File Systems (compressed, network hosted, etc...): /vsimem, /vsizip, /vsitar, /vsicurl, ...</i>.</p>
<p>If the destination path is an existing directory, the file will be moved to it.</p>
<p>It can move files and directories between different virtual file systems, but this will involve copying and deletion.</p>
<p>Note that for cloud object storage, moving/renaming a directory may involve renaming all files it contains recursively, and is thus not an atomic operation (and could be slow and expensive on directories with many files!)</p>
<p>This is implemented by <i>VSIMove()</i>.</p>
<p>This is an analog of the UNIX <b>mv</b> command, and <b>gdal vsi mv</b> is an alias for <b>gdal vsi move</b>.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Rename a file within the same virtual file system</h3> 
<pre>$ gdal vsi move /vsis3/bucket/my.tif /vsis3/bucket/new_name.tif
</pre>
<h3>Example 2: Move a file into another directory within the same virtual file system</h3> 
<pre>$ gdal vsi move /vsis3/bucket/my.tif /vsis3/bucket/existing_subdir
</pre>
<h3>Example 3: Move a directory between two different virtual file systems</h3> 
<pre>$ gdal vsi move /vsis3/bucket/my_directory /vsigs/bucket/
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
