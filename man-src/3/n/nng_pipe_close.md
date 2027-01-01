---
title: "nng_pipe_close(3)"
name: "nng_pipe_close"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pipe_close/"
description: "nng_pipe_close – close pipe"
---

<p>nng_pipe_close – close pipe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_pipe_close(nng_pipe p);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_pipe_close() function closes the supplied pipe, <i>p</i>. Messages that have been submitted for sending may be flushed or delivered, depending upon the transport.</p>
<p>Further attempts to use the pipe after this call returns will result in NNG_ECLOSED.</p>

<p><br/>
<b>Tip</b></p><p>Pipes are automatically closed when their creator closes, or when the <br/> remote peer closes the underlying connection.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>The pipe <i>p</i> is already closed or was never opened.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_options(5), nng_pipe(5), nng(7)</p>
