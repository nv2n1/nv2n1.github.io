---
title: "nng_aio_set_input(3)"
name: "nng_aio_set_input"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_set_input/"
description: "nng_aio_set_input – set input parameter"
---

<p>nng_aio_set_input – set input parameter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_set_input(nng_aio *aio, unsigned int index, void *param);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_set_input() function sets the input parameter at <i>index</i> to <i>param</i> for the asynchronous operation associated with <i>aio</i>.</p>
<p>The type and semantics of input parameters are determined by specific operations; the caller must supply appropriate inputs for the operation to be performed.</p>
<p>The valid values of <i>index</i> range from zero (0) to three (3), as no operation currently defined can accept more than four parameters. (This limit could increase in the future.)</p>

<p><br/>
<b>Note</b></p><p>If the <i>index</i> does not correspond to a defined input for the operation, <br/> then this function will have no effect.</p>
 
<p><br/>
<b>Important</b></p><p>It is an error to call this function while the <i>aio</i> is currently <br/> in use by an active asynchronous operation.</p>
 <p>An input parameter set with this function may be retrieved later with the nng_aio_get_input() function.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_get_input(3), nng_aio_get_output(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
