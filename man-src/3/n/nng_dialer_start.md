---
title: "nng_dialer_start(3)"
name: "nng_dialer_start"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_dialer_start/"
description: "nng_dialer_start – start dialer"
---

<p>nng_dialer_start – start dialer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_dialer_start(nng_dialer d, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_dialer_start() function starts the dialer <i>d</i>.</p>
<p>This causes the dialer to start connecting to the address with which it was created.</p>
<p>When a connection is established, it results in a pipe being created, which will be attached to the dialer’s socket.</p>
<p>Normally, the first attempt to connect to the dialer’s address is done synchronously, including any necessary name resolution. As a result, a failure, such as if the connection is refused, will be returned immediately, and no further action will be taken.</p>
<p>However, if the special value NNG_FLAG_NONBLOCK is supplied in <i>flags</i>, then the connection attempt is made asynchronously.</p>
<p>Furthermore, if the connection was closed for a synchronously dialed connection, the dialer will still attempt to redial asynchronously.</p>

<p><br/>
<b>Tip</b></p><p>While NNG_FLAG_NONBLOCK can help an application be more resilient, <br/> it also generally makes diagnosing failures somewhat more difficult.</p>
 <p>Once a dialer has started, it is generally not possible to change its configuration.</p> <h2>RETURN VALUES</h2>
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
<p>An invalid set of <i>flags</i> was specified.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EPEERAUTH</p>
<p>Authentication or authorization failure.</p>
<p>NNG_EPROTO</p>
<p>A protocol error occurred.</p>
<p>NNG_ESTATE</p>
<p>The dialer <i>d</i> is already started.</p>
<p>NNG_EUNREACHABLE</p>
<p>The remote address is not reachable.</p> <h2>SEE ALSO</h2>
<p>nng_dial(3), nng_dialer_create(3) nng_strerror(3), nng_dialer(5), nng(7)</p>
