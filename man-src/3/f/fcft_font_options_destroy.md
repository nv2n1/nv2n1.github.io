---
title: "fcft_font_options_destroy(3)"
name: "fcft_font_options_destroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_font_options_destroy/"
description: "fcft_font_options_destroy – free fcft_font_options objects"
---

<p>fcft_font_options_destroy – free fcft_font_options objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
void fcft_font_options_destroy(struct fcft_font_options *options);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_font_options_destroy</b>() frees the <b>fcft_font_options</b> object <i>options</i>, which must have been created with <b>fcft_font_options_create()</b>.</p>
<p><i>options</i> may be NULL, in which case <b>fcft_font_options_destroy</b>() is a no-op.</p> <h2>SEE ALSO</h2>
<p><b>fcft_font_options_create</b>()</p>
