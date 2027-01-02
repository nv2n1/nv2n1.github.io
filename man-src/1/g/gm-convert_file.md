---
title: "gm-convert_file(1)"
name: "gm-convert_file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm-convert_file/"
description: "gm-convert_file – converts files from within GNUmed"
---

<p><b>gm-convert_file</b> - converts files from within GNUmed</p>

 <h2>SYNOPSIS</h2>
<pre><code>gm-convert_file &lt;input file&gt; &lt;target mime type&gt; &lt;target file extension&gt; &lt;target filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gm-convert_file</b> is a helper script which GNUmed uses to convert files from one format into another as needed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>input file</b></dt> 
<dd>The file to convert.</dd> 
<dt><b>target mime type</b></dt> 
<dd>The mime type into which to convert the input file.</dd> 
<dt><b>target file extension</b></dt> 
<dd>The extension of the target filename <p>Some programs (say, convert of ImageMagick fame) use this (rather than the target mime type) to determine the target format.</p> </dd> 
<dt><b>target filename</b></dt> 
<dd>The filename under which to store the converted file.   </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-convert/">convert</a>(1)</b></dt> 
 
<dt><b>http://www.gnumed.de</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Karsten Hilbert &lt;karsten.hilbert@gmx.net&gt; for the Debian GNU/Linux system (but may be used by others).</p>
