---
title: "g3toxwd(1)"
name: "g3toxwd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g3toxwd/"
description: "g3toxwd – converts a Group 3 fax file into a displayable xwd file"
---

<p>g3toxwd – converts a Group 3 fax file into a displayable xwd file</p> <h2>SYNOPSIS</h2>
<pre><code>g3toxwd [-kludge] [-reversebits] [-scale N] [-aspect N] [-skiprows N] [-name xwdname] [g3file]</code></pre><h2>DESCRIPTION</h2>
<p>Reads a Group 3 fax file (raw or digifax) as input. If no filename is given, stdin is used. Produces a displayable xwd file as output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-kludge</b></dt> 
<dd>Tells <i>g3toxwd</i> to skip the first lines for synchronisation.</dd> 
<dt><b>-reversebits</b></dt> 
<dd>Tells <i>g3toxwd</i> to interpret bits least-significant first, instead of the default most-significant first. Apparently some fax modems do it one way and others do it the other way. If you get a whole bunch of &quot;invalid code&quot; messages, try using this flag.</dd> 
<dt><b>-scale N</b></dt> 
<dd>Scale the output to match the printer resolution and paper size, the default of 0.58 will do in most cases.</dd> 
<dt><b>-aspect N</b></dt> 
<dd>Scale the output to match the printer resolution and paper size, the default of 1.0 will do for high resolution faxes, 2.0 will do for low resolution faxes.</dd> 
<dt><b>-skiprows N</b></dt> 
<dd>N faxrows of the input file will be skipped.</dd> 
<dt><b>-name &lt;name&gt;</b></dt> 
<dd>The name &lt;name&gt; will be put in the output file for xwd.</dd>
</dl> <h2>REFERENCES</h2>
<p>The standard for Group 3 fax is defined in CCITT Recommendation T.4.</p> <h2>BUGS</h2>
<p>Long fax files are not handled properly. Output size fixed 1000x1350 pixels defined at compile time. Please report bugs to chel@vangennip.nl</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pbmtog3/">pbmtog3</a>(1), <a href="/docs/linux/man/5-pbm/">pbm</a>(5), <a href="/docs/linux/man/1-g3cat/">g3cat</a>(1), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8), mgetty(1)</p> <h2>AUTHOR</h2>
<p><i>g3toxwd</i> is Copyright (C) 1994 by Chel van Gennip, &lt;chel@vangennip.nl&gt;. Sources of <i>g3topbm</i> and <i>pbmtoxwd</i> programs in Jef Poskanzers <i>pbmplus</i> package have been used, but al lot of code has been changed or added to simplify its use for displaying faxes. Value added: low use of memory, fast scaling.</p>
