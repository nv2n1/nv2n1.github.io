---
title: "nng_listener_close(3)"
name: "nng_listener_close"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_listener_close/"
description: "nng_listener_close – close listener"
---

<p>nng_listener_close – close listener</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_listener_close(nng_listener l);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_listener_close() function closes the listener <i>l</i>. This also closes any pipes that have been created by the listener.</p>
<p>Once this function returns, the listener <i>l</i> and any of its resources are deallocated. Therefore it is an error to attempt to access <i>l</i> after this function has returned. (Attempts to do so will result in NNG_ECLOSED errors.)</p>
<p>Listeners are implicitly closed when the socket they are associated with is closed.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>Parameter <i>l</i> does not refer to an open listener.</p> <h2>SEE ALSO</h2>
<p>nng_close(3), nng_listen(3), nng_listener_create(3) nng_strerror(3), nng_listener(5), nng(7)</p>
