---
title: "rgb2pat(1)"
name: "rgb2pat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgb2pat/"
description: "rgb2pat – Converts an image file from 24-bit RGB to PAT format."
---

<p>rgb2pat – Converts an image file from 24-bit RGB to PAT format.</p> <h2>SYNOPSIS</h2>
<pre><code>rgb2pat infile width height</code></pre><h2>DESCRIPTION</h2>
<p><b>rgb2pat</b> is a program that converts an image file from 24-bit RGB to PAT format.</p>
<p>infile is an 24-bit RGB file of width/height; the resulting .pat file is written to stdout. The file can be used with <b>visgrep(1)</b> to scrape screen content.</p>
 <h2>OPTIONS</h2>
<p>This command does not have any options.</p>
 <h2>SEE ALSO</h2>
<p><b>pat2ppm</b>(1), <b>patextract</b>(1), <b>png2pat</b>(1), <b>visgrep</b>(1), <b>xte</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>rgb2pat</b> was written by Steve Slaven &lt;bpk@hoopajoo.net&gt;.</p>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian project (but may be used by others).</p>
