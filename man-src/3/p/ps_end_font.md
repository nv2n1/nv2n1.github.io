---
title: "PS_end_font(3)"
name: "ps_end_font"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_end_font/"
description: "PS_end_font – Ends a Type3 font"
---

<p>PS_end_font – Ends a Type3 font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_end_font(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Finishes a Type3 font and makes it ready for use by <b>PS_set_font(3)</b>.</p>
<p><b>PS_end_font</b> has been introduced in version 0.4.0 of pslib.</p> <h2>SEE ALSO</h2>
<p>PS_begin_font(3), PS_begin_glyph(3), PS_end_glyph(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
