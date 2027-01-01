---
title: "g3tolj(1)"
name: "g3tolj"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g3tolj/"
description: "g3tolj – converts a Group 3 fax file into a printable HP-PCL file"
---

<p>g3tolj – converts a Group 3 fax file into a printable HP-PCL file</p> <h2>SYNOPSIS</h2>
<pre><code>g3tolj [-kludge] [-reversebits] [-scale N] [-aspect N] [-resolution 75|100|150|300] [-compress 0|1|2] [-pagelength N] [-duplength N] [g3file]</code></pre><h2>DESCRIPTION</h2>
<p>Reads a Group 3 fax file (raw or digifax) as input. If no filename is given, stdin is used. Produces a printable HP-PCL file as output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-kludge</b></dt> 
<dd>Tells <i>g3tolj</i> to skip the first lines for synchronisation.</dd> 
<dt><b>-reversebits</b></dt> 
<dd>Tells <i>g3tolj</i> to interpret bits least-significant first, instead of the default most-significant first. Apparently some fax modems do it one way and others do it the other way. If you get a whole bunch of &quot;invalid code&quot; messages, try using this flag.</dd> 
<dt><b>-scale N</b></dt> 
<dd>Scale the output to match the printer resolution and paper size, the default of 1.40 will do in most cases.</dd> 
<dt><b>-aspect N</b></dt> 
<dd>Scale the output to match the printer resolution and paper size, the default of 1.0 will do for high resolution faxes, 2.0 will do for low resolution faxes.</dd> 
<dt><b>-resolution 75|100|150|300</b></dt> 
<dd>Selects print resolution. The default is 300.</dd> 
<dt><b>-compress 0|1|2</b></dt> 
<dd>Selects compression method for the print output. 0 = none, 1 = rll, 2 = tiff. The default is 0.</dd> 
<dt><b>-pagelength N</b></dt> 
<dd>Defines the pagelength in inches, the default is 10.95. After this length a pagebreak is generated and the last part of the previous page is duplicated on the next page</dd> 
<dt><b>-duplength N</b></dt> 
<dd>Defines the length in inches that will be duplicated after a pagebreak, The default is 0.7.</dd>
</dl> <h2>REFERENCES</h2>
<p>The standard for Group 3 fax is defined in CCITT Recommendation T.4.</p> <h2>BUGS</h2>
<p>Please report bugs to chel@vangennip.nl</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pbmtog3/">pbmtog3</a>(1), <a href="/docs/linux/man/5-pbm/">pbm</a>(5), <a href="/docs/linux/man/1-g3cat/">g3cat</a>(1), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8), mgetty(1)</p> <h2>AUTHOR</h2>
<p><i>g3tolj</i> is Copyright (C) 1994 by Chel van Gennip, &lt;chel@vangennip.nl&gt;. Sources of <i>g3topbm</i> and <i>pbmtolj</i> programs in Jef Poskanzers <i>pbmplus</i> package have been used, but al lot of code has been changed or added to simplify its use for printing faxes. Value added: low use of memory, fast scaling, printing of long faxes with page breaks, print file compression (by John Watson)</p>
