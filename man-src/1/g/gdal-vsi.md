---
title: "gdal-vsi(1)"
name: "gdal-vsi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi/"
description: "gdal-vsi – Entry point for GDAL Virtual System Interface (VSI) commands"
---

<p>gdal-vsi – Entry point for GDAL Virtual System Interface (VSI) commands</p>
<p>Added in version 3.11.</p>

<p>The subcommands of <b>gdal vsi</b> allow manipulation of files located on the <i>GDAL Virtual File Systems (compressed, network hosted, etc...): /vsimem, /vsizip, /vsitar, /vsicurl, ...</i>.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - copy:   Copy files located on GDAL Virtual System Interface (VSI). (alias: cp)
  - delete: Delete files located on GDAL Virtual System Interface (VSI). (alias: rm, rmdir, del)
  - list:   List files of one of the GDAL Virtual System Interface (VSI). (alias: ls)
  - move:   Move/rename a file/directory located on GDAL Virtual System Interface (VSI). (alias: mv, ren, rename)
  - sozip:  Seek-optimized ZIP (SOZIP) commands.
  - sync:   Synchronize source and target file/directory located on GDAL Virtual System Interface (VSI).
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]</code></pre><h2>AVAILABLE SUB-COMMANDS</h2> <ul> <li><i>gdal vsi copy</i></li> <li><i>gdal vsi delete</i></li> <li><i>gdal vsi list</i></li> <li><i>gdal vsi move</i></li> <li><i>gdal vsi sync</i></li> <li><i>gdal vsi sozip</i></li>
</ul><h2>EXAMPLES</h2> <h3>Example 1: Listing recursively files in /vsis3/bucket with details</h3> 
<pre>$ gdal vsi list -lR /vsis3/bucket
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
