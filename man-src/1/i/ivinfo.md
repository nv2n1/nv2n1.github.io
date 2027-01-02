---
title: "ivinfo(1)"
name: "ivinfo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ivinfo/"
description: "ivinfo – Prints information about Inventor files"
---

<p>ivinfo – Prints information about Inventor files</p> <h2>SYNOPSIS</h2>
<pre><code>ivinfo [-h] [file]</code></pre><h2>DESCRIPTION</h2>
<p><i>ivinfo</i> prints (to standard output) information about the named file. (If no input file is given, <i>ivinfo</i> reads from the standard input.) The information includes whether the file is in ASCII or binary format, and, for each scene graph in the file, the number of nodes in the graph and the contents of any <i>SoInfo</i> nodes contained in it.</p> <h2>OPTIONS</h2>
<p>The following command line options are allowed:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints out the usage for the command.</dd>
</dl> <h2>SOURCE CODE</h2>
<p>Note that the source code to <i>ivinfo</i> comes with the <i>Open Inventor 3d Toolkit.</i></p> <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample 3D data files /usr/share/src/Inventor/tools/ivinfo/* - Source to ivinfo</p> <h2>SEE ALSO</h2>
<p>gview, inventor, ivcat, ivview, drop, maze, noodle, qmorf, revo, showcase, textomatic</p>
