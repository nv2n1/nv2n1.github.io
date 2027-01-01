---
title: "nng_aio_get_output(3)"
name: "nng_aio_get_output"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_get_output/"
description: "nng_aio_get_output – return output result"
---

<p>nng_aio_get_output – return output result</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void *nng_aio_get_output(nng_aio *aio, unsigned int index);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_get_output() function returns the output result at <i>index</i> resulting from the asynchronous operation associated with <i>aio</i>.</p>
<p>The type and semantics of output parameters are determined by specific operations.</p>

<p><br/>
<b>Note</b></p><p>If the <i>index</i> does not correspond to a defined output for the operation, <br/> or the operation did not succeed, then the return value will be NULL.</p>
 
<p><br/>
<b>Important</b></p><p>It is an error to call this function while the <i>aio</i> is currently <br/> in use by an active asynchronous operation, or if no operation has been performed using the <i>aio</i> yet.</p>
 <h2>RETURN VALUES</h2>
<p>The <i>index</i>th result of the operation, or NULL.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_get_output(3), nng_aio_set_input(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
