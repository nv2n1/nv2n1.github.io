---
title: "nng_listener_create(3)"
name: "nng_listener_create"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_listener_create/"
description: "nng_listener_create – create listener"
---

<p>nng_listener_create – create listener</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_listener_create(nng_listener *listenerp, nng_socket s, const char *url);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_listener_create() function creates a newly initialized nng_listener object, associated with socket <i>s</i>, and configured to listen at the address specified by <i>url</i>, and stores a pointer to at the location referenced by <i>listenerp</i>.</p>
<p>Listeners are used to accept connections initiated by remote dialers. An incoming connection generally results in a pipe being created and attached to the socket <i>s</i>. Unlike dialers, listeners generally can create many pipes, which may be open concurrently.</p>

<p><br/>
<b>Tip</b></p><p>While it is convenient to think of listeners as servers, the <br/> relationship between the listener or dialer is orthogonal to any server or client status that might be associated with a given protocol. For example, a <i>req</i> socket might have associated dialers, but might also have associated listeners. It may even have some of each at the same time!</p>
 <p>The listener is not started, but may be further configured with the nng_listener_setopt() family of functions.</p>
<p>Once it is fully configured, the listener may be started using the nng_listener_start() function.</p>

<p><br/>
<b>Tip</b></p><p>If no specific configuration is required, consider using the <br/> simpler nng_listen() function instead.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EADDRINVAL</p>
<p>An invalid <i>url</i> was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p> <h2>SEE ALSO</h2>
<p>nng_dialer_create(3) nng_listen(3), nng_listener_close(3), nng_listener_getopt(3), nng_listener_setopt(3), nng_listener_start(3), nng_strerror(3), nng_listener(5), nng(7)</p>
