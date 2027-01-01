---
title: "gdal-vsi-list(1)"
name: "gdal-vsi-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi-list/"
description: "gdal-vsi-list – List files of one of the GDAL Virtual System Interface (VSI)"
---

<p>gdal-vsi-list – List files of one of the GDAL Virtual System Interface (VSI)</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi list [OPTIONS] &lt;FILENAME&gt;
List files of one of the GDAL Virtual System Interface (VSI).
Positional arguments:
  --filename &lt;FILENAME&gt;                                File or directory name [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format. OUTPUT-FORMAT=json|text
  -l, --long, --long-listing                           Use a long listing format
  -R, --recursive                                      List subdirectories recursively
  --depth &lt;DEPTH&gt;                                      Maximum depth in recursive mode
  --abs, --absolute-path                               Display absolute path
  --tree                                               Use a hierarchical presentation for JSON output</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vsi list</b> list files of <i>GDAL Virtual File Systems (compressed, network hosted, etc...): /vsimem, /vsizip, /vsitar, /vsicurl, ...</i>.</p>
<p>This is the equivalent of the UNIX <b>ls</b> command, and <b>gdal vsi ls</b> is an alias for <b>gdal vsi list</b>.</p>
<p>By default, it outputs file names, at the immediate level, without details, and in JSON format.</p> <h3>Options</h3> <dl> 
<dt><b>--filename &lt;FILENAME&gt;</b></dt> 
<dd>Any file name or directory name, of one of the GDAL Virtual file systems. Required.</dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format json|text</b></dt> 
<dd>Which output format to use. Default is JSON, and starting with GDAL 3.12, text when invoked from command line.</dd>
</dl><dl> 
<dt><b>-l, --long, --long-listing</b></dt> 
<dd>Use a long listing format, adding permissions, file size and last modification date.</dd>
</dl><dl> 
<dt><b>-R, --recursive</b></dt> 
<dd>List subdirectories recursively. By default the depth is unlimited, but it can be reduced with <i>--depth</i>.</dd>
</dl><dl> 
<dt><b>--depth &lt;DEPTH&gt;</b></dt> 
<dd>Maximum depth in recursive mode. 1 corresponds to no recursion, 2 to the immediate subdirectories, etc.</dd>
</dl><dl> 
<dt><b>--abs, --absolute-path</b></dt> 
<dd>Whether to report file names as absolute paths. By default, they are relative to the input file name.</dd>
</dl><dl> 
<dt><b>--tree</b></dt> 
<dd>Use a hierarchical presentation for JSON output, instead of a flat list. Only valid when <i>--output-format</i> is set to <b>json</b> (or let at its default value).</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Listing recursively files in /vsis3/bucket with details</h3> 
<pre>$ gdal vsi list -lR /vsis3/bucket
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
