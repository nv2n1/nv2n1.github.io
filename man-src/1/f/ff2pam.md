---
title: "ff2pam(1)"
name: "ff2pam"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ff2pam/"
description: "ff2pam – convert farbfeld to PAM"
---

<p><code>ff2pam</code> – convert farbfeld to PAM</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ff2pam</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ff2pam</code> reads a farbfeld(5) image from stdin, converts it to PAM (16-bit RGBA) and writes the result to stdout.</p>
<p>In case of an error <code>ff2pam</code> writes a diagnostic message to stderr.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Image processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ <code>ff2pam</code> &lt; image.ff &gt; image.pam</p>
<p>$ bunzip2 &lt; image.ff.bz2 | <code>ff2pam</code> &gt; image.pam</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), farbfeld(5)</p> <h2>AUTHORS</h2>
<p>Mattias Andrée &lt;<a href="mailto:maandree@kth.se">maandree@kth.se</a>&gt;</p>
