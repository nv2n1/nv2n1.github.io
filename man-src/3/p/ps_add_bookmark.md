---
title: "PS_add_bookmark(3)"
name: "ps_add_bookmark"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_add_bookmark/"
description: "PS_add_bookmark – Add bookmark to current page"
---

<p>PS_add_bookmark – Add bookmark to current page</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_add_bookmark(PSDoc *psdoc, const char *text, int parent, int open)</code></pre><h2>DESCRIPTION</h2>
<p>Adds a bookmark for the current page. Bookmarks usually appear in PDF-Viewers left of the page in a hierachical tree. Clicking on a bookmark will jump to the given page.</p>
<p>The parameter <b>parent</b> is another bookmark which is used as the parent of the new bookmark. If <b>open</b> is unequal to zero the bookmark will be shown open by the pdf viewer.</p>
<p>The bookmark has no meaning if the document is printed or viewed but it will be used if the document is converted to pdf by either Acrobat Distiller™ or Ghostview.</p>
<p>The returned value is a reference for the bookmark. It is only used if the bookmark shall be used as a parent.</p> <h2>RETURN VALUE</h2>
<p>Returns the identifier of the bookmark or zero in case of an error. The identifier is a positiv number.</p> <h2>SEE ALSO</h2>
<p>PS_add_launchlink(3), PS_add_pdflink(3), PS_add_weblink(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
