---
title: "cpicomp(1)"
name: "cpicomp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpicomp/"
description: "cpicomp – compress a CPI codepage by converting it to DRFONT format"
---

<p>cpicomp – compress a CPI codepage by converting it to DRFONT format</p> <h2>SYNOPSIS</h2>
<pre><code>cpicomp [--nointer] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>cpicomp converts codepage from the wasteful FONT or FONT.NT format to the more efficient DRFONT format.</p> <h2>OPTIONS</h2>
<p><b>--nointer</b> Normally CPI files are saved interleaved, with the data for each codepage following immediately after the header. With this option, all the headers are saved followed by all the data. It is particularly inadvisable to use this option on a DRFONT file, because the resulting font will not be handled correctly by the DRDOS MODE command.</p> <h2>SEE ALSO</h2>
<p>cpidcomp(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
