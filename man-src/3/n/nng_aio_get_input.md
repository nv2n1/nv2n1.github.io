---
title: "nng_aio_get_input(3)"
name: "nng_aio_get_input"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_get_input/"
description: "nng_aio_get_input – return input parameter"
---

<p>nng_aio_get_input – return input parameter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void *nng_aio_get_input(nng_aio *aio, unsigned int index);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_get_input() function returns the value of the input parameter previously set at <i>index</i> on <i>aio</i> with the nng_aio_set_input() function.</p>
<p>The valid values of <i>index</i> range from zero (0) to three (3), as no operation currently defined can accept more than four parameters. (This limit could increase in the future.) If the index supplied is outside of this range, or of the input parameter was not previously set, then NULL is returned.</p> <h2>RETURN VALUES</h2>
<p>Value previously set, or NULL.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_get_output(3), nng_aio_set_input(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
