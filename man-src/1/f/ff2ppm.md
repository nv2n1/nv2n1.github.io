---
title: "ff2ppm(1)"
name: "ff2ppm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ff2ppm/"
description: "ff2ppm – convert farbfeld to PPM"
---

<p><code>ff2ppm</code> – convert farbfeld to PPM</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ff2ppm</code></td> <td>[<code>-b</code> <var>colour</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ff2ppm</code> reads a farbfeld(5) image from stdin, converts it to PPM (16-Bit RGB P6 binary format) and writes the result to stdout.</p>
<p>In case of an error <code>ff2ppm</code> writes a diagnostic message to stderr.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-b</code> <var>colour</var></dt> 
<dd>Blend the transparent colours with <var>colour</var> specified as rgb, rrggbb or rrrrggggbbbb. The default is fff.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Image processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ <code>ff2ppm</code> &lt; image.ff &gt; image.ppm</p>
<p>$ bunzip2 &lt; image.ff.bz2 | <code>ff2ppm</code> -b 0f0 &gt; image.ppm</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), farbfeld(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
