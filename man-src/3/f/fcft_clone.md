---
title: "fcft_clone(3)"
name: "fcft_clone"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_clone/"
description: "fcft_clone – copy an already instantiated font"
---

<p>fcft_clone – copy an already instantiated font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
struct fcft_font *fcft_clone(const struct fcft_font *font);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_clone</b>() creates a new instance by copying <i>font</i>. fcft internally uses reference counting, making this operation very fast (much faster than explicitly instantiating a new font using <b>fcft_from_name</b>()).</p>
<p>To free all resources associated with the both the original font, and the cloned font, <b>fcft_destroy</b>() must be called for <b>both</b> the original font, <b>and</b> the clone.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fcft_clone</b>() returns a pointer to a new <b>fcft_font</b> object. On error, NULL is returned.</p> <h2>SEE ALSO</h2>
<p><b>fcft_from_name</b>(), <b>fcft_from_name2</b>(), <b>fcft_destroy</b>()</p>
