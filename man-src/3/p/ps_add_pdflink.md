---
title: "PS_add_pdflink(3)"
name: "ps_add_pdflink"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_add_pdflink/"
description: "PS_add_pdflink – Adds link to a page in a second pdf document"
---

<p>PS_add_pdflink – Adds link to a page in a second pdf document</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_add_pdflink(PSDoc *psdoc, float llx, float lly, float urx, float ury, char *filename, int page, const char *dest)</code></pre><h2>DESCRIPTION</h2>
<p>Places a hyperlink at the given position pointing to a second pdf document. Clicking on the link will branch to the document at the given page. The first page in a document has number 1. The parameter <b>dest</b> determines how the document is being viewed. It can be 'fitpage', 'fitwidth', `fitheight', or `fitbbox'.</p>
<p>The hyperlink start is a rectangle with its lower left corner at (<b>llx</b>, <b>lly</b>) and its upper right corner at (<b>urx</b>, <b>ury</b>). The rectangle has by default a thin blue border.</p>

<p>The hyperlink will not be visible if the document is printed or viewed but it will show up if the document is converted to pdf by either Acrobat Distiller™ or Ghostview.</p> <h2>SEE ALSO</h2>
<p>PS_add_launchlink(3), PS_add_locallink(3), PS_add_weblink(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
