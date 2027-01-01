---
title: "nng_dial(3)"
name: "nng_dial"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_dial/"
description: "nng_dial – create and start dialer"
---

<p>nng_dial – create and start dialer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_dial(nng_socket s, const char *url, nng_dialer *dp, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_dial() function creates a newly initialized nng_dialer object, associated with socket <i>s</i>, and configured to dial the address specified by <i>url</i>, and starts it. If the value of <i>dp</i> is not NULL, then the newly created dialer is stored at the address indicated by <i>dp</i>.</p>
<p>Dialers initiate a remote connection to a listener. Upon a successful connection being established, they create a pipe, add it to the socket, and then wait for that pipe to be closed. When the pipe is closed, the dialer attempts to re-establish the connection. Dialers will also periodically retry a connection automatically if an attempt to connect asynchronously fails.</p>

<p><br/>
<b>Tip</b></p><p>While it is convenient to think of dialers as clients, the relationship <br/> between the listener or dialer is orthogonal to any server or client status that might be associated with a given protocol. For example, a <i>req</i> socket might have associated dialers, but might also have associated listeners. It may even have some of each at the same time!</p>
 <p>Normally, the first attempt to connect to the address indicated by <i>url</i> is done synchronously, including any necessary name resolution. As a result, a failure, such as if the connection is refused, will be returned immediately, and no further action will be taken.</p>
<p>However, if the special value NNG_FLAG_NONBLOCK is supplied in <i>flags</i>, then the connection attempt is made asynchronously.</p>
<p>Furthermore, if the connection was closed for a synchronously dialed connection, the dialer will still attempt to redial asynchronously.</p>

<p><br/>
<b>Tip</b></p><p>While NNG_FLAG_NONBLOCK can help an application be more resilient, <br/> it also generally makes diagnosing failures somewhat more difficult.</p>
 <p>Because the dialer is started immediately, it is generally not possible to apply extra configuration; if that is needed applications should consider using nng_dialer_create() and nng_dialer_start() instead.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EADDRINVAL</p>
<p>An invalid <i>url</i> was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_ECONNREFUSED</p>
<p>The remote peer refused the connection.</p>
<p>NNG_ECONNRESET</p>
<p>The remote peer reset the connection.</p>
<p>NNG_EINVAL</p>
<p>An invalid set of <i>flags</i> or an invalid <i>url</i> was specified.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EPEERAUTH</p>
<p>Authentication or authorization failure.</p>
<p>NNG_EPROTO</p>
<p>A protocol error occurred.</p>
<p>NNG_EUNREACHABLE</p>
<p>The remote address is not reachable.</p> <h2>SEE ALSO</h2>
<p>nng_dialer_close(3), nng_dialer_create(3) nng_dialer_start(3), nng_listen(3), nng_strerror(3), nng_dialer(5), nng_pipe(5), nng(7)</p>
