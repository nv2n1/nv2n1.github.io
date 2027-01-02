---
title: "woff2sfnt-zopfli(1)"
name: "woff2sfnt-zopfli"
section: "1"
letter: "w"
url: "/docs/linux/man/1-woff2sfnt-zopfli/"
description: "woff2sfnt-zopfli – decode WOFF file woff, writing OpenType data to stdout"
---

<p>woff2sfnt-zopfli – decode WOFF file <i>woff</i>, writing OpenType data to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>woff2sfnt-zopfli [-v | -m | -p] woff</code></pre><h2>DESCRIPTION</h2>
<p>Decodes WOFF file <i>woff</i>, writing OpenType data to <b>stdout</b>.</p>
<p>This is a modified version of the <b>woff2sfnt</b>(1) utility that uses Zopfli as a compression algorithm instead of <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>write font version to <b>stdout</b></dd> 
<dt><b>-m</b></dt> 
<dd>write WOFF metadata block to <b>stdout</b></dd> 
<dt><b>-p</b></dt> 
<dd>write private data block to <b>stdout</b></dd>
</dl> <h2>NOTES</h2>
<p>Only one of <b>-v</b>, <b>-m</b>, <b>-p</b> may be used at a time.</p> <h2>SEE ALSO</h2>
<p><b>sfnt2woff-zopfli</b>(1), <b>woff2sfnt</b>(1), <b>sfnt2woff</b>(1)</p>
