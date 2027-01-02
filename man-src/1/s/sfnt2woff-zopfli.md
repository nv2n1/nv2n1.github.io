---
title: "sfnt2woff-zopfli(1)"
name: "sfnt2woff-zopfli"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfnt2woff-zopfli/"
description: "sfnt2woff-zopfli – package OpenType otffile as WOFF, creating otffile.woff"
---

<p>sfnt2woff-zopfli – package OpenType <i>otffile</i> as WOFF, creating <i>otffile</i>.woff</p> <h2>SYNOPSIS</h2>
<pre><code>sfnt2woff-zopfli [-v maj.min] [-m metadata.xml] [-p private.dat] otffile</code></pre><h2>DESCRIPTION</h2>
<p>Packages OpenType <i>otffile</i> as WOFF, creating <i>otffile</i>.woff.</p>
<p>This is a modified version of the <b>sfnt2woff</b>(1) utility that uses Zopfli as a compression algorithm instead of <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> <i>maj</i>.<i>min</i></dt> 
<dd>set font version number (major and minor, both integers)</dd> 
<dt><b>-m</b> <i>metadata.xml</i></dt> 
<dd>include metadata from <i>metadata.xml</i> (not validated)</dd> 
<dt><b>-n</b> <i>iterations</i></dt> 
<dd>number of zopfli iterations (default = 15)</dd> 
<dt><b>-p</b> <i>private.dat</i></dt> 
<dd>include private data block</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>woff2sfnt-zopfli</b>(1), <b>sfnt2woff</b>(1), <b>woff2sfnt</b>(1)</p>
