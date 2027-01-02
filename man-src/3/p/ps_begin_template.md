---
title: "PS_begin_template(3)"
name: "ps_begin_template"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_begin_template/"
description: "PS_begin_template – Starts a new template"
---

<p>PS_begin_template – Starts a new template</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_begin_template(PSDoc *psdoc, float width, float height)</code></pre><h2>DESCRIPTION</h2>
<p>Starts a new template which must be ended by <b>PS_end_template(3)</b>. Templates are similar to macros which can be placed on a page like images. Within a template one can call any drawing function. Once a template has been ended by <b>PS_end_template(3)</b> it can be placed on a page by <b>PS_place_image(3)</b>. Templates are commonly used for repeating objects like page headers in order to minimize the document size.</p>
<p>If image reuse is not turned off (since version 0.4.5 of pslib it is always turned on), <b>PS_place_image(3)</b> 			may also be called within a template in order to include eps or raster images.</p> <h2>RETURN VALUE</h2>
<p>Returns an id for referencing the template.</p> <h2>SEE ALSO</h2>
<p>PS_end_template(3), PS_place_image(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
