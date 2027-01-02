---
title: "lc_ctx_free(3)"
name: "lc_ctx_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_ctx_free/"
description: "lc_ctx_new, lc_ctx_free – create and free Librecast contexts"
---

<p>lc_ctx_new, lc_ctx_free – create and free Librecast contexts</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
lc_ctx_t *lc_ctx_new(void);
void lc_ctx_free(lc_ctx_t *ctx);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_ctx_new</b>() creates a new Librecast context and sets up the environment. Call <b>lc_ctx_free</b>(3) when done.</p>
<p><b>lc_ctx_free</b>() invalidates and frees a Librecast context created with <b>lc_ctx_new</b>(3)</p> <h2>RETURN VALUE</h2>
<p><b>lc_ctx_new</b>() returns a pointer to a <i>lc_ctx_t</i> handle. On error returns NULL and sets <i>errno</i> to <b>ENOMEM</b>.</p>
<p>The <b>lc_ctx_free</b>() function returns no value.</p> <h2>ERRORS</h2>
<p><b>lc_ctx_new</b>() can fail with the following error:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory. Possibly, the application hit the <b>RLIMIT_AS</b> or <b>RLIMIT_DATA</b> limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd>
</dl> <h2>EXAMPLE</h2> <h3>Program source</h3>

<pre>lc_ctx_t *lctx;
lctx = lc_ctx_new();
/* your Librecast program here */
lc_ctx_free(lctx); /* free context when done */
</pre> <h2>SEE ALSO</h2>
<p><b>lc_ctx_free</b>(3)</p>
