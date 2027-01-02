---
title: "loc_new(3)"
name: "loc_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_new/"
description: "loc_new – Create a new libloc context"
---

<p>loc_new – Create a new libloc context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/libloc.h&gt;
struct loc_ctx;
int loc_new(struct loc_ctx** ctx);
struct loc_ctx* loc_ref(struct loc_ctx* ctx);
struct loc_ctx* loc_unref(struct loc_ctx* ctx);</code></pre><h2>DESCRIPTION</h2>
<p>Every operation in libloc requires to set up a context first. This is done by calling loc_new(3).</p>
<p>Every time another part of your code is holding a reference to the context, you will need to call loc_ref() to increase the reference counter. If you no longer need the context, you will need to call loc_unref().</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
