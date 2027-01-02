---
title: "PS_delete(3)"
name: "ps_delete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_delete/"
description: "PS_delete – Deletes all resources of a PostScript document"
---

<p>PS_delete – Deletes all resources of a PostScript document</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_delete(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Mainly frees memory used by the document. Also closes a file, if it was not closed before with PS_close(3). You should in any case close the file with PS_close(3) before, because PS_close(3) not just closes the file but also outputs a last line containing the PostScript comment with the number of pages in the document. Without this comment, a PostScript viewer may not show the number of pages propperly.</p> <h2>SEE ALSO</h2>
<p>PS_close(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
