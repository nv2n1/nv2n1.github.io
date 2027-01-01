---
title: "mkesdb(1)"
name: "mkesdb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkesdb/"
description: "mkesdb – Create encoding scheme database (esdb) files for oficonv"
---

<p>mkesdb – Create encoding scheme database (esdb) files for oficonv</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkesdb [-d] [-m] [-o outfile] infile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkesdb</b> utility generates a conversion catalog for the oficonv library. The generated data includes a list of supported encodings and their most important characteristics, such as the decoder module to use.</p> <h2>PARAMETERS</h2>
<pre>infile  input file (from oficonv/datasrc/esdb) to be converted</pre> <h2>OPTIONS</h2> <h3>general options</h3>
<pre>  -d    debug mode, print debug information
  -m    process directory catalog or alias file,
        instead of an encoding description
  -o    [f]ilename: string
        store output in file f</pre> <h2>EXIT STATUS</h2>
<p>The <b>mkesdb</b> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>mkcsmapper</b>(1)</p> <h2>COPYRIGHT</h2>
<p>This man page is derived from the FreeBSD mkesdb man page, Copyright (C) 2009 Gabor Kovesdan gabor@FreeBSD.org</p>
