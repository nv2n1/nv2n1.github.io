---
title: "cpidcomp(1)"
name: "cpidcomp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpidcomp/"
description: "cpidcomp – compress a CPI codepage by converting it to DRFONT format"
---

<p>cpidcomp – compress a CPI codepage by converting it to DRFONT format</p> <h2>SYNOPSIS</h2>
<pre><code>cpidcomp [--nointer] [--nt] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>cpidcomp converts codepage from the efficient but DRDOS-specific DRFONT format to the more wasteful FONT or FONT.NT format.</p> <h2>OPTIONS</h2>
<p><b>--nointer</b> Normally CPI files are saved interleaved, with the data for each codepage following immediately after the header. With this option, all the headers are saved followed by all the data. Some utilities will not handle this layout very well. <b>--nt</b> Save in the FONT.NT format used by Windows NT rather than the FONT format used by MSDOS.</p> <h2>SEE ALSO</h2>
<p>cpicomp(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
