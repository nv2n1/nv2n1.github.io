---
title: "transformtags(1)"
name: "transformtags"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transformtags/"
description: "transformtags – apply MNI transform to a tag file"
---

<p>transformtags – apply MNI transform to a tag file</p>
 <h2>SYNOPSIS</h2>
<pre><code>transformtags [-vol1] [-vol2] [-transformation transform.xfm] infile.tag outfile.tag</code></pre><h2>DESCRIPTION</h2>
<p><b>transformtags</b> applies the specified transformation to one of the two sets of tags in the tag file. The default is to apply the transformation to the tags of the second volume. Use <b>-vol1</b> to transform the first volume's tag. Only one volume at a time may be transformed.</p>
<p>The transformation must be specified using the <b>-transformation</b> option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-vol1</b></dt> 
<dd>Transform tags for volume 1.</dd> 
<dt><b>-vol2</b></dt> 
<dd>Transform tags for volume 2 (default).</dd> 
<dt><b>-transformation</b> <i>filename.xfm</i></dt> 
<dd>Name of transformation file (default is internal identity transform).</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 Peter Neelin</p>
