---
title: "ff2png(1)"
name: "ff2png"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ff2png/"
description: "ff2png – convert farbfeld to PNG"
---

<p><code>ff2png</code> – convert farbfeld to PNG</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ff2png</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ff2png</code> reads a farbfeld(5) image from stdin, converts it to PNG (16-bit RGBA) and writes the result to stdout.</p>
<p>In case of an error <code>ff2png</code> writes a diagnostic message to stderr.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Image processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ <code>ff2png</code> &lt; image.ff &gt; image.png</p>
<p>$ bunzip2 &lt; image.ff.bz2 | <code>ff2png</code> &gt; image.png</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), farbfeld(5)</p> <h2>AUTHORS</h2>
<p>Laslo Hunhold &lt;<a href="mailto:dev@frign.de">dev@frign.de</a>&gt;</p>
