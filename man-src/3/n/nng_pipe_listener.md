---
title: "nng_pipe_listener(3)"
name: "nng_pipe_listener"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pipe_listener/"
description: "nng_pipe_listener – return listener that created pipe"
---

<p>nng_pipe_listener – return listener that created pipe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
nng_listener nng_pipe_listener(nng_pipe p);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_pipe_listener() function returns the nng_listener that created the pipe <i>p</i>. If the pipe was not created by a listener, then the returned value will have an identifier (nng_listener_id()) of -1.</p> <h2>RETURN VALUES</h2>
<p>This function returns the listener that created the pipe, unless it was not created by a listener, in which case a value initialized with NNG_LISTENER_INITIALIZER will be returned.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_pipe(5), nng_listener(5), nng(7)</p>
