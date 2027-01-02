---
title: "nxdir(1)"
name: "nxdir"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxdir/"
description: "nxdir – inspect a NeXus file non interactively"
---

<p>nxdir – inspect a NeXus file non interactively</p> <h2>SYNOPSIS</h2>
<pre><code>nxdir filename [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nxdir</b> allows to retrieve the structure and/or data of a NeXus file.</p> <h2>OPTIONS</h2>
<p>About NXdir</p>
<dl> 
<dt><b>-h|--help</b></dt> 
<dd>Print help information and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<p>Node Selection</p>
<dl> 
<dt><b>-p <i>path</i></b></dt> 
<dd>Path inside the file to look in. This can be absolute or relative and can be class or name of a given field. To anchor the path at the beginning or end place a &quot;/&quot; there. To specify that a level must exist, but the name or class can be anything, use a dot &quot;.&quot;. To specify that any number of levels can exist, use a star &quot;*&quot;.</dd>
</dl>
<p>Output Control</p>
<dl> 
<dt><b>-o/+o</b></dt> 
<dd>Print (or not) the value of selected nodes, if possible. Defaults to false (+o).</dd> 
<dt><b>-l|--max-array</b></dt> 
<dd>Change the number of elements that are printed for arrays. Forces &quot;-o&quot;. (default: 10)</dd> 
<dt><b>-t|--tree-mode <i>value</i></b></dt> 
<dd>Sets the formatting of the tree. Allowed values are: script, multi, tree. Default is <b>script</b>.</dd> 
<dt><b>--path-mode <i>value</i></b></dt> 
<dd>Select whether paths are written with names or classes. Allowed values are: name, class, both. Default is <b>name</b>.</dd> 
<dt><b>--data-mode <i>value</i></b></dt> 
<dd>How data is printed. Allowed value is script</dd> 
<dt><b>--printline <i>value</i></b></dt> 
<dd>How data is printed with respect to tree. Allowed values is single</dd> 
<dt><b>--write-data <i>filename</i></b></dt> 
<dd>Select a file to write out selected NXdata to.</dd> 
<dt><b>--dump <i>filename</i></b></dt> 
<dd>Generate a binary dump of the selected node.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nxbrowse</b>(1) <b>http://www.nexusformat.org</b></p> <h2>AUTHOR</h2>
<p>nxdir was originally written by P. F. Peterson &lt;petersonpf@ornl.gov&gt;</p>
<p>This manual page was written by Tobias Richter &lt;Tobias.Richter@diamond.ac.uk&gt; and may be used by others.</p>
