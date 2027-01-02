---
title: "libmawk_uninitialize(3)"
name: "libmawk_uninitialize"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_uninitialize/"
description: "libmawk_uninitialize – destroy a libmawk context"
---

<p>libmawk_uninitialize – destroy a libmawk context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
void libmawk_uninitialize(mawk_state_t * m);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_uninitialize</b>() function destroys a context previously created using libmawk_initialize() or libmawk_initialize_stage1() call. It unloads scripts and frees all memory of the context.</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk),</p>
