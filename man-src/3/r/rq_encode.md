---
title: "rq_encode(3)"
name: "rq_encode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rq_encode/"
description: "rq_encode – encode data with RaptorQ"
---

<p>rq_encode – encode data with RaptorQ</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lcrq.h&gt;
int rq_encode(rq_t *rq, void *data, const size_t len);</code></pre><p>Compile and link with -llcrq.</p><h2>DESCRIPTION</h2>
<p>This function is used to prepare data for the generation of encoding (original or repair) symbols.</p>
<p>Calls to API functions that generate symbols, such as <b>rq_symbol<i>(3),</i></b> <b>rq_symbol_random<i>(3)</i></b> <i>and</i> <i>must be preceded with a call to</i> <b>rq_encode()</b></p>
<p><b>rq_encode</b> must be called with a pointer to valid rq_t context, <i>rq</i> and a pointer to <i>data</i> to be encoded of length <i>len</i> bytes.</p>
<p>The object pointed to by <i>data</i> will be used to generate RaptorQ intermediate symbols as per RFC6330. These are referenced by the rq context, and will be free()d when <b>rq_free<i>(3)</i></b> <i>is called, along with the context itself.</i></p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. If encoding fails, the function returns -1.</p> <h2>SEE ALSO</h2>
<p><b>rq_init</b>(3), <b>rq_free</b>(3), <b>rq_decode</b>(3), <b>rq_symbol</b>(3), <b>lcrq</b>(7)</p>
