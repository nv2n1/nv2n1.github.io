---
title: "lc_channel_rq(3)"
name: "lc_channel_rq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_rq/"
description: "lc_channel_rq – return lcrq handle for channel"
---

<p>lc_channel_rq – return lcrq handle for channel</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
rq_t *lc_channel_rq(lc_channel_t *chan);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_channel_rq</b> function returns the lcrq (RaptorQ) handle for channel <i>chan</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>lc_channel_rq</b> function returns a pointer to the lcrq handle associated with the channel, or NULL if none set.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new</b>(3), <b>lc_ctx_free</b>(3), <b>lc_channel_new</b>(3), <b>lcrq</b>(7)</p>
