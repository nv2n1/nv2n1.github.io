---
title: "nng_pipe_id(3)"
name: "nng_pipe_id"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pipe_id/"
description: "nng_pipe_id – return numeric pipe identifier"
---

<p>nng_pipe_id – return numeric pipe identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_pipe_id(nng_pipe p);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_pipe_id() function returns a positive identifier for the pipe <i>p</i>, if it is valid. Otherwise it returns -1.</p>

<p><br/>
<b>Note</b></p><p>A pipe is considered valid if it was ever created by the socket. <br/> Pipes that are allocated on the stack or statically should be initialized with the macro NNG_PIPE_INITIALIZER to ensure that they cannot be confused with a valid pipe.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the positive value for the pipe identifier, or -1 if the pipe is invalid.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_pipe(5), nng(7)</p>
