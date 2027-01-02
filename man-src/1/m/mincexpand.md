---
title: "mincexpand(1)"
name: "mincexpand"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincexpand/"
description: "mincexpand – expands a compressed minc file, if necessary."
---

<p>mincexpand – expands a compressed minc file, if necessary.</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincexpand [&lt;options&gt;] &lt;infile&gt; [&lt;outfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincexpand</i> expands a compressed, packed, gzipped or zipped minc file into a temporary file using gunzip (or zcat or pcat) and prints out the name of the new file. If the input file is not compressed, then nothing is done and the original file name is printed. A second line is printed, indicating whether the name is that of a new temporary file (&quot;Temporary&quot;) or that of the original file (&quot;Original&quot;). If no output file name is given, then the program generates its own.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-header_only</b></dt> 
<dd>Expand only enough of the file to be able to read the header.</dd> 
<dt><b>-all_data</b></dt> 
<dd>Expand the whole file (default).</dd> 
<dt><b>-name_only</b></dt> 
<dd>Print out only the file name, not the status (Temporary or Original).</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1995 by Peter Neelin</p>
