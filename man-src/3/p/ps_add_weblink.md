---
title: "PS_add_weblink(3)"
name: "ps_add_weblink"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_add_weblink/"
description: "PS_add_weblink – Adds link to a web location"
---

<p>PS_add_weblink – Adds link to a web location</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_add_weblink(PSDoc *psdoc, float llx, float lly, float urx, float ury, char *url)</code></pre><h2>DESCRIPTION</h2>
<p>Places a hyperlink at the given position pointing to a web page. The hyperlink start is a rectangle with its lower left corner at (<b>llx</b>, <b>lly</b>) and its upper right corner at (<b>urx</b>, <b>ury</b>). The rectangle has by default a thin blue border.</p>

<p>The hyperlink will not be visible if the document is printed or viewed but it will show up if the document is converted to pdf by either Acrobat Distiller™ or Ghostview.</p> <h2>SEE ALSO</h2>
<p>PS_add_launchlink(3), PS_add_pdflink(3), PS_add_locallink(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
