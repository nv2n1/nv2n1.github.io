---
title: "png2ff(1)"
name: "png2ff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-png2ff/"
description: "png2ff – convert PNG to farbfeld"
---

<p><code>png2ff</code> – convert PNG to farbfeld</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>png2ff</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>png2ff</code> reads a PNG image from stdin, converts it to farbfeld(5) and writes the result to stdout.</p>
<p>In case of an error <code>png2ff</code> writes a diagnostic message to stderr.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Image processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ <code>png2ff</code> &lt; image.png &gt; image.ff</p>
<p>$ <code>png2ff</code> &lt; image.png | bzip2 &gt; image.ff.bz2</p> <h2>SEE ALSO</h2>
<p>2ff(1), <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), farbfeld(5)</p> <h2>AUTHORS</h2>
<p>Laslo Hunhold &lt;<a href="mailto:dev@frign.de">dev@frign.de</a>&gt;</p>
