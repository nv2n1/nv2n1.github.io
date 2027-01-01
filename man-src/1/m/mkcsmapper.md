---
title: "mkcsmapper(1)"
name: "mkcsmapper"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkcsmapper/"
description: "mkcsmapper – Create csmapper conversion files for oficonv"
---

<p>mkcsmapper – Create csmapper conversion files for oficonv</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkcsmapper [-d] [-m | -p] [-o outfile] [infile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkcsmapper</b> utility generates binary conversion data from plain text conversion tables for the oficonv library. The conversion data has three components: The conversion mapping between specific character encodings, a directory of available mapping files, and a pivot file, which contains the possible source and destination encoding pairs or the set of mappings to use for a compound encoding.</p> <h2>PARAMETERS</h2>
<pre>infile  input file (from oficonv/datasrc/csmapper) to be converted</pre> <h2>OPTIONS</h2> <h3>general options</h3>
<pre>  -d    debug mode, print debug information
  -m    create directory of available mapping files
  -p    create pivot file
  -o    [f]ilename: string
        store output in file f</pre> <h2>EXIT STATUS</h2>
<p>The <b>mkcsmapper</b> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>mkesdb</b>(1)</p> <h2>COPYRIGHT</h2>
<p>This man page is derived from the FreeBSD mkcsmapper man page, Copyright (C) 2009 Gabor Kovesdan gabor@FreeBSD.org</p>
