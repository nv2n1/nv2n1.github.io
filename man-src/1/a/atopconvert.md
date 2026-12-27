---
title: "atopconvert(1)"
name: "atopconvert"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atopconvert/"
description: "atopconvert – convert raw log file to newer version"
---

<p><b>atopconvert</b> - convert raw log file to newer version</p> <h2>SYNOPSIS</h2>
<pre><code>atopconvert [-t version ] rawinput [rawoutput]</code></pre><h2>DESCRIPTION</h2>
<p>The program <i>atopconvert</i> can be used to convert the layout of a raw log file to a newer version. The only mandatory argument is the name of the raw input file. When no output file is specified on the command line, <i>atopconvert</i> only shows the version of the input file. When the name of an output file is specified, the input file will be converted to the output file, or just copied when the input file already has the required version.</p>
<p>The program <i>atopconvert</i> converts the input file (by default) to the format used by the newest version of <i>atop</i> and writes to the output file. With the <b>-t</b> option, an alternative target version can be specified for the output file (instead of the newest version) in the format <i>major.minor</i> (example: 2.3). <br/> After the conversion is finished, the output file can be read by the newer version of <i>atop</i> or can even be extended by that <i>atop</i> version.</p> <h2>NOTES</h2>
<p>The raw input file should be at least of version 2.0!</p>
<p>Files can only be upgraded to higher version, but not downgraded.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-atop/">atop</a>(1),</b> <b><a href="/docs/linux/man/1-atopsar/">atopsar</a>(1),</b> <b>atopcat(1),</b> <b>atophide(1)</b> <br/> <b>https://www.atoptool.nl</b></p> <h2>AUTHOR</h2>
<p>Gerlof Langeveld (gerlof.langeveld@atoptool.nl)</p>
