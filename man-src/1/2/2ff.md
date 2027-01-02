---
title: "2ff(1)"
name: "2ff"
section: "1"
letter: "2"
url: "/docs/linux/man/1-2ff/"
description: "2ff – convert image to farbfeld"
---

<p><code>2ff</code> – convert image to farbfeld</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>2ff</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>2ff</code> reads an image from stdin, converts it to farbfeld(5) and writes the result to stdout.</p>
<p><code>2ff</code> is a wrapper script around the farbfeld conversion tools with a fallback to obtaining a PNG using <a href="/docs/linux/man/1-imagemagick/">ImageMagick</a>(1) and passing it through png2ff(1).</p>
<p>In case of an error <code>2ff</code> writes a diagnostic message to stderr.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Image processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ <code>2ff</code> &lt; image.* &gt; image.ff</p>
<p>$ <code>2ff</code> &lt; image.* | bzip2 &gt; image.ff.bz2</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), <a href="/docs/linux/man/1-imagemagick/">ImageMagick</a>(1), farbfeld(5)</p> <h2>AUTHORS</h2>
<p>Laslo Hunhold &lt;<a href="mailto:dev@frign.de">dev@frign.de</a>&gt;</p>
