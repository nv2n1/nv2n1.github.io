---
title: "ippevepcl(7)"
name: "ippevepcl"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ippevepcl/"
description: "ippevepcl/ps – pcl and postscript print commands for ippeveprinter"
---

<p>ippevepcl/ps – pcl and postscript print commands for ippeveprinter</p> <h2>SYNOPSIS</h2>
<pre><code>ippevepcl [ filename ]
  
  ippeveps [ filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ippevepcl</b> and <b>ippeveps</b> are print commands for <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1). As with all print commands, these commands read either the filename specified on the command-line or from the standard input. Output is sent to the standard output. Status and progress messages are sent to the standard error.</p>
<p><b>ippevepcl</b> prints to B&amp;W HP PCL laser printers and supports printing of HP PCL (application/vnd.hp-pcl), PWG Raster (image/pwg-raster), and Apple Raster (image/urf) print files.</p>
<p><b>ippeveps</b> print to Adobe PostScript printers and supports printing of PDF (application/pdf), PostScript (application/postscript), JPEG (image/jpeg), PWG Raster (image/pwg-raster), and Apple Raster (image/urf) print files. Printer-specific commands are read from a supplied PPD file. If no PPD file is specified, generic commands suitable for any Level 2 or Level 3 PostScript printer are used instead to specify duplex printing and media size.</p> <h2>EXIT STATUS</h2>
<p>These programs return 1 on error and 0 on success.</p> <h2>ENVIRONMENT</h2>
<p>These program inherit the environment provided by the <b>ippeveprinter</b> program.</p> <h2>SEE ALSO</h2>
<p><b>ippeveprinter</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
