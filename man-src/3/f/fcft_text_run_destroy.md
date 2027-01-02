---
title: "fcft_text_run_destroy(3)"
name: "fcft_text_run_destroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_text_run_destroy/"
description: "fcft_text_run_destroy – free fcft_text_run objects"
---

<p>fcft_text_run_destroy – free fcft_text_run objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
void fcft_text_run_destroy(struct fcft_text_run *run);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_text_run_destroy</b>() frees the <b>fcft_text_run</b> object <i>run</i>, which must have been created with <b>fcft_text_run_rasterize</b>().</p>
<p>Note that it is ok to call <b>fcft_destroy</b>() on the font object that was used to rasterize the text-run, before freeing the text-run itself. I.e. applications may cache text-runs beyond the life time of the font object.</p>
<p><i>run</i> may be NULL, in which case <b>fcft_text_run_destroy</b>() is a no-op.</p> <h2>SEE ALSO</h2>
<p><b>fcft_text_run_rasterize</b>()</p>
