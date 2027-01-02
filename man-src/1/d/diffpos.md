---
title: "diffpos(1)"
name: "diffpos"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diffpos/"
description: "diffpos – compare two processed data files"
---

<p>diffpos – compare two processed data files</p> <h2>SYNOPSIS</h2>
<pre><code>diffpos FILE1 FILE2 [THRESHOLD]</code></pre><h2>DESCRIPTION</h2>
<p>Diffpos reports stations which are in one file but not the other, and also stations which have moved by more than a specified threshold distance in X, Y, or Z. <i>THRESHOLD</i> is a distance in metres and defaults to 0.01m if not specified.</p>
<p>Note that the input files can be any format the &quot;img&quot; library can read (and can be different formats), so it works with Survex <b>.3d</b> and <b>.pos</b> files, Compass <b>.plt</b> and <b>.plf</b> files, CMAP <b>.sht</b>, <b>.adj</b> and <b>.una</b> files.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--help</b></b></dt> 
<dd>display short help and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>output version information and exit</dd>
</dl><h2>SEE ALSO</h2>
<p><b>aven</b>(1), <b>cavern</b>(1), <b>dump3d</b>(1), <b>extend</b>(1), <b>sorterr</b>(1), <b>survexport</b>(1)</p> <h2>Copyright</h2>
<p>1998-2025</p>
