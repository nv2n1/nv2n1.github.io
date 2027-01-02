---
title: "PS_close(3)"
name: "ps_close"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_close/"
description: "PS_close – Closes a PostScript document"
---

<p>PS_close – Closes a PostScript document</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_close(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Closes the PostScript document. It will not close a file pointer passed to PS_open_fp(3). It only closes files which were opened by pslib itself.</p>
<p>This function outputs a last line into the PostScript document, which is a PostScript comment containing the number of pages. It also writes the bookmark tree.</p> <h2>SEE ALSO</h2>
<p>PS_open_fp(3), PS_open_file(3), PS_delete(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
