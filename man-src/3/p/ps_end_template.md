---
title: "PS_end_template(3)"
name: "ps_end_template"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_end_template/"
description: "PS_end_template – Ends a template"
---

<p>PS_end_template – Ends a template</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_end_template(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Ends the current template. Since templates cannot be nested there is no need to specify the template. Once a template is ended it can be used like an image, e.g. place on page with <b>PS_place_image(3)</b>.</p> <h2>SEE ALSO</h2>
<p>PS_begin_template(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
