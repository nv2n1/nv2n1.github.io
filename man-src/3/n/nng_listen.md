---
title: "nng_listen(3)"
name: "nng_listen"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_listen/"
description: "nng_listen – create and start listener"
---

<p>nng_listen – create and start listener</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_listen(nng_socket s, const char *url, nng_listener *lp, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_listen() function creates a newly initialized nng_listener object, associated with socket <i>s</i>, and configured to listen at the address specified by <i>url</i>, and starts it. If the value of <i>lp</i> is not NULL, then the newly created listener is stored at the address indicated by <i>lp</i>.</p>
<p>Listeners are used to accept connections initiated by remote dialers. An incoming connection generally results in an nng_pipe object being created and attached to the socket <i>s</i>. Unlike dialers, listeners generally can create many pipes, which may be open concurrently.</p>
<p>The <i>flags</i> argument is ignored, but reserved for future use.</p>

<p><br/>
<b>Tip</b></p><p>While it is convenient to think of listeners as servers, the <br/> relationship between the listener or dialer is orthogonal to any server or client status that might be associated with a given protocol. For example, a <i>req</i> socket might have associated dialers, but might also have associated listeners. It may even have some of each at the same time!</p>
 <p>Because the listener is started immediately, it is generally not possible to apply extra configuration; if that is needed applications should consider using nng_listener_create() and nng_listener_start() instead.</p>
<p>The created listener will continue to accept new connections, associating their pipes with the socket, until either it or the socket <i>s</i> is closed.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EADDRINUSE</p>
<p>The address specified by <i>url</i> is already in use.</p>
<p>NNG_EADDRINVAL</p>
<p>An invalid <i>url</i> was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_EINVAL</p>
<p>An invalid set of <i>flags</i> or an invalid <i>url</i> was specified.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p> <h2>SEE ALSO</h2>
<p>nng_dial(3), nng_listener_close(3), nng_listener_create(3) nng_listener_start(3), nng_strerror(3), nng_listener(5), nng(7)</p>
