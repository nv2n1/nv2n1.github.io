---
title: "PS_set_info(3)"
name: "ps_set_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_set_info/"
description: "PS_set_info – Sets information fields of document"
---

<p>PS_set_info – Sets information fields of document</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_set_info(PSDoc *p, const char *key, const char *val)</code></pre><h2>DESCRIPTION</h2>
<p>Sets certain information fields of the document. This fields will be shown as a comment in the header of the PostScript file. The values which can be set are Keywords, Subject, Title, Creator, Author, BoundingBox, Orientation. Be aware that some of them has a meaning to PostScript viewers.</p>
<p>The BoundingBox is usually set to the value given to the first page. This only works if PS_findfont(3) has not been called before. In such cases the BoundingBox would be left unset unless you set it explicitly with this function.</p> <h2>SEE ALSO</h2>
<p>PS_findfont(3), PS_begin_page(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
