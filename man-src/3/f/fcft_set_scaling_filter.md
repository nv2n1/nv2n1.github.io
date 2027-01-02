---
title: "fcft_set_scaling_filter(3)"
name: "fcft_set_scaling_filter"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_set_scaling_filter/"
description: "fcft_set_scaling_filter – configures the filter to use when downscaling bitmap fonts"
---

<p>fcft_set_scaling_filter – configures the filter to use when downscaling bitmap fonts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
bool fcft_set_scaling_filter(enum fcft_scaling_filter filter);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_set_scaling_filter</b>() configures the filter the use when downscaling bitmap fonts (typically emoji fonts). The setting affects <b>all</b> font instances.</p>
<p>This function does <b>not</b> clear the glyph caches and should therefore be called before any calls to <b>fcft_codepoint_rasterize</b>().</p>
<p>Possible values for <i>filter</i> are:</p>

<ul> <li><b>FCFT_SCALING_FILTER_NONE</b></li> <li><b>FCFT_SCALING_FILTER_NEAREST</b></li> <li><b>FCFT_SCALING_FILTER_BILINEAR</b></li> <li><b>FCFT_SCALING_FILTER_IMPULSE</b></li> <li><b>FCFT_SCALING_FILTER_BOX</b></li> <li><b>FCFT_SCALING_FILTER_LINEAR</b></li> <li><b>FCFT_SCALING_FILTER_CUBIC</b></li> <li><b>FCFT_SCALING_FILTER_GAUSSIAN</b></li> <li><b>FCFT_SCALING_FILTER_LANCZOS2</b></li> <li><b>FCFT_SCALING_FILTER_LANCZOS3</b></li> <li><b>FCFT_SCALING_FILTER_LANCZOS3_STRETCHED</b></li>
</ul>
<p><b>FCFT_SCALING_FILTER_NONE</b> disables filtering.</p>
<p><b>FCFT_SCALING_FILTER_NEAREST</b> and <b>FCFT_SCALING_FILTER_BILINEAR</b> are traditional filters, with <i>nearest</i> being the fastest.</p>
<p>The rest are separable convolution filters.</p>
<p>If this function is not called, fcft defaults to <b>FCFT_SCALING_FILTER_CUBIC</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fcft_set_scaling_filter</b>() returns true. On error, false is returned.</p> <h2>EXAMPLE</h2>
<p>See <b>fcft_from_name</b>()</p>
