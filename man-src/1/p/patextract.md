---
title: "patextract(1)"
name: "patextract"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patextract/"
description: "patextract – Extract a part of a PNG image file"
---

<p>patextract – Extract a part of a PNG image file</p> <h2>SYNOPSIS</h2>
<pre><code>patextract infile x y width height</code></pre><h2>DESCRIPTION</h2>
<p><b>patextract</b> is a program that extracts a part of a PNG image file and output that part in PAT format.</p>
<p>infile.png is an RGB or RGBA PNG file; the resulting part of the image is written in PAT format to stdout. The file can be used with <b>visgrep(1)</b> to scrape screen content.</p>
 <h2>OPTIONS</h2>
<p>This command does not have any options.</p>
 <h2>SEE ALSO</h2>
<p><b>pat2ppm</b>(1), <b>patextract</b>(1), <b>rgb2pat</b>(1), <b>visgrep</b>(1), <b>xte</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>png2pat</b> was written by Steve Slaven &lt;bpk@hoopajoo.net&gt;.</p>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian project (but may be used by others).</p>
