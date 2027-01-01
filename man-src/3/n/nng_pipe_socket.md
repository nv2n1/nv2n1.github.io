---
title: "nng_pipe_socket(3)"
name: "nng_pipe_socket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pipe_socket/"
description: "nng_pipe_socket – return owning socket for pipe"
---

<p>nng_pipe_socket – return owning socket for pipe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
nng_socket nng_pipe_socket(nng_pipe p);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_pipe_socket() function returns the nng_socket associated with the pipe <i>p</i>.</p>

<p><br/>
<b>Note</b></p><p>The returned socket may be closed or in the process of closing, in <br/> which case it will not be usable with other functions.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the socket associated with the pipe.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_pipe(5), nng_socket(5), nng(7)</p>
