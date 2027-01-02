---
title: "mincheader(1)"
name: "mincheader"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincheader/"
description: "mincheader – prints out header information for a minc file"
---

<p>mincheader – prints out header information for a minc file</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincheader [-data] &lt;infile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincheader</i> prints out the header information for a minc file in cdl format (the netCDF text format). <i>Mincheader</i> simply calls <i>mincdump</i>, writing out all information except the image data. If the input file is compressed, then its header is decompressed and only the header is printed. If the <b>-data</b> option is given, then the whole file is decompressed and all data (except the image) is dumped.</p>
 <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
