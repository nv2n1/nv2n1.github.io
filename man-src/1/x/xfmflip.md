---
title: "xfmflip(1)"
name: "xfmflip"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfmflip/"
description: "xfmflip – flip an MNI transform file"
---

<p>xfmflip – flip an MNI transform file</p>
 <h2>SYNOPSIS</h2>
<pre><code>xfmflip in.xfm out.xfm</code></pre><h2>DESCRIPTION</h2>
<p><i>xfmflip</i> flips an input transform <i>input.xfm</i> about an axis (x, y or z) and puts the result in the file <i>result.xfm</i>. The default flip is about the X axis (Left-Right) but can be changed to the Y axis (via the -y option) or Z axis (-z)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out extra progress information while running.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite any existing output file</dd> 
<dt><b>-fake</b></dt> 
<dd>Don't actually run the commands, just echo them to STDOUT  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Janke Vladimir Fonov</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 2007 Andrew Janke - a.janke@gmail.com</p>
