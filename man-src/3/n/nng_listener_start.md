---
title: "nng_listener_start(3)"
name: "nng_listener_start"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_listener_start/"
description: "nng_listener_start – start listener"
---

<p>nng_listener_start – start listener</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_listener_start(nng_listener l, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_listener_start() function starts the listener <i>l</i>.</p>
<p>This causes the listener to bind to the address it was created with, and to start accepting connections from remote dialers. Each new connection results in an nng_pipe object, which will be attached to the listener’s socket.</p>
<p>The <i>flags</i> argument is ignored, but reserved for future use.</p>
<p>Once a listener has started, it is generally not possible to change its configuration.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>Parameter <i>l</i> does not refer to an open listener.</p>
<p>NNG_ESTATE</p>
<p>The listener <i>l</i> is already started.</p> <h2>SEE ALSO</h2>
<p>nng_listen(3), nng_listener_create(3) nng_listener(5), nng_strerror(3), nng(7)</p>
