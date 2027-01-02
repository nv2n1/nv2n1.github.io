---
title: "rq_free(3)"
name: "rq_free"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rq_free/"
description: "rq_init, rq_free – create and free RaptorQ contexts"
---

<p>rq_init, rq_free – create and free RaptorQ contexts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lcrq.h&gt;
rq_t *rq_init(const uint64_t F, const uint16_t T);
void rq_free(rq_t *rq);</code></pre><p>Compile and link with -llcrq.</p><h2>DESCRIPTION</h2>
<p><b>rq_init</b>() creates a new RaptorQ context and sets up the environment.</p>
<p><i>F</i> The size of the object to encode. This must be a positive integer up to 946270874880.</p>
<p><i>T</i> The symbol size. This is generally the size of the packet payload we intend to send. This must be a multiple of the Alignment parameter (4).</p>
<p>Call <b>rq_free</b>(3) when done.</p>
<p><b>rq_free</b>() invalidates and frees a RaptorQ context created with <b>rq_init</b>(3)</p> <h2>RETURN VALUE</h2>
<p><b>rq_init</b>() returns a pointer to a <i>rq_t</i> handle. On error returns NULL and sets <i>errno</i> to <b>ENOMEM</b>.</p>
<p>The <b>rq_free</b>() function returns no value.</p> <h2>ERRORS</h2>
<p><b>rq_init</b>() can fail with the following errors:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory. Possibly, the application hit the <b>RLIMIT_AS</b> or <b>RLIMIT_DATA</b> limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd>
</dl> <h2>EXAMPLE</h2> <h3>Program source</h3>

<pre>rq_t *rq;
rq = rq_init(filesize, 1024);
/* your program here */
rq_free(rq); /* free context when done */
</pre> <h2>SEE ALSO</h2>
<p><b>rq_encode</b>(3), <b>rq_decode</b>(3), <b>rq_symbol</b>(3), <b>lcrq</b>(7)</p>
