---
title: "nng_aio_set_output(3)"
name: "nng_aio_set_output"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_set_output/"
description: "nng_aio_set_output – set output result"
---

<p>nng_aio_set_output – set output result</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_set_output(nng_aio *aio, unsigned int index, void *result);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_set_output() function sets the output result at <i>index</i> to <i>result</i> for the asynchronous operation associated with <i>aio</i>.</p>
<p>The type and semantics of output results are determined by specific operations; the operation must supply appropriate output results when the operation completes successfully.</p>
<p>The valid values of <i>index</i> range from zero (0) to three (3), as no operation currently defined can return more than four results. (This limit could increase in the future.)</p>

<p><br/>
<b>Note</b></p><p>Note that attempts to set results with an <i>index</i> greater than <br/> three (3) will be ignored.</p>
 <p>An output result set with this function may be retrieved later with the nng_aio_get_output() function.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_finish(3), nng_aio_get_output(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
