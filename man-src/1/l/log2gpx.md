---
title: "log2gpx(1)"
name: "log2gpx"
section: "1"
letter: "l"
url: "/docs/linux/man/1-log2gpx/"
description: "log2gpx – Convert Dire Wolf log files to GPX format."
---

<p>log2gpx – Convert Dire Wolf log files to GPX format.</p>

 <h2>SYNOPSIS</h2>
<p>log2gpx [ file ... ]</p><p>The command line can contain one or more log file names. If no files are specified, stdin is used.</p><p>The result is always written to stdout. Redirect stdout to save results to a file.</p><h2>DESCRIPTION</h2>
<p><b>log2gpx</b> converts Dire Wolf log files to the GPX format used by many mapping applications.</p>
<p>Stationary entities are converted to waypoints. Moving entities are converted to tracks.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>None.</dt> 

</dl> <h2>EXAMPLES</h2>
<p><b>direwolf -l logdir</b></p>
<p><b>log2gpx logdir/* &gt; everybody.gpx</b></p>
<p><b>egrep -e '^[^,]+,[^,]+,[^,]+,WB2OSZ,' logdir/* | log2gpx &gt; justme.gpx</b></p>

 <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>
