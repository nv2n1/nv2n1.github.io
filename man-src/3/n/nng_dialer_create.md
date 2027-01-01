---
title: "nng_dialer_create(3)"
name: "nng_dialer_create"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_dialer_create/"
description: "nng_dialer_create – create dialer"
---

<p>nng_dialer_create – create dialer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_dialer_create(nng_dialer *dialerp, nng_socket s, const char *url);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_dialer_create() function creates a newly initialized nng_dialer object, associated with socket <i>s</i>, and configured to connect to the address specified by <i>url</i>, and stores a pointer to at the location referenced by <i>dialerp</i>.</p>
<p>Dialers initiate a remote connection to a listener. Upon a successful connection being established, they create a pipe, add it to the socket, and then wait for that pipe to be closed. When the pipe is closed, they will re-initiate the connection. Dialers will also periodically retry a connection automatically if an attempt to connect asynchronously fails.</p>

<p><br/>
<b>Tip</b></p><p>While it is convenient to think of dialers as clients, the relationship <br/> between the listener or dialer is orthogonal to any server or client status that might be associated with a given protocol. For example, a <i>req</i> socket might have associated dialers, but might also have associated listeners. It may even have some of each at the same time!</p>
 <p>The dialer is not started, but may be further configured with the nng_dialer_setopt() family of functions.</p>
<p>Once it is fully configured, the dialer may be started using the nng_dialer_start() function.</p>

<p><br/>
<b>Tip</b></p><p>If no specific configuration is required, consider using the <br/> simpler nng_dial() function instead.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EADDRINVAL</p>
<p>An invalid <i>url</i> was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p> <h2>SEE ALSO</h2>
<p>nng_dial(3), nng_dialer_close(3), nng_dialer_getopt(3), nng_dialer_setopt(3), nng_dialer_start(3), nng_listener_create(3) nng_strerror(3), nng_dialer(5), nng(7)</p>
