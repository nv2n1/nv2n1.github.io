---
title: "nng_pipe_notify(3)"
name: "nng_pipe_notify"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pipe_notify/"
description: "nng_pipe_notify – register pipe notification callback"
---

<p>nng_pipe_notify – register pipe notification callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef enum {
        NNG_PIPE_EV_ADD_PRE,
        NNG_PIPE_EV_ADD_POST,
        NNG_PIPE_EV_REM_POST,
} nng_pipe_ev;
typedef void (*nng_pipe_cb)(nng_pipe, nng_pipe_ev, void *);
int nng_pipe_notify(nng_socket s, nng_pipe_ev ev, nng_pipe_cb cb, void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_pipe_notify() function registers the callback function <i>cb</i> to be called whenever a pipe the pipe event specified by <i>ev</i> occurs on the socket <i>s</i>. The callback <i>cb</i> will be passed <i>arg</i> as its final argument.</p>
<p>A different callback may be supplied for each event. Each event may have at most one callback registered. Registering a callback implicitly unregisters any previously registered.</p>
<p>The following pipe events are supported:</p>
<p>NNG_PIPE_EV_ADD_PRE</p>
<p>This event occurs after a connection and negotiation has completed, but before the pipe is added to the socket. If the pipe is closed (using nng_pipe_close()) at this point, the socket will never see the pipe, and no further events will occur for the given pipe.</p>
<p>NNG_PIPE_EV_ADD_POST</p>
<p>This event occurs after the pipe is fully added to the socket. Prior to this time, it is not possible to communicate over the pipe with the socket.</p>
<p>NNG_PIPE_EV_REM_POST</p>
<p>This event occurs after the pipe has been removed from the socket. The underlying transport may be closed at this point, and it is not possible communicate using this pipe.</p>

<p><br/>
<b>Warning</b></p><p>The callback <i>cb</i> function must <b>not</b> attempt to perform any <br/> accesses to the socket, as it is called with a lock on the socket held! Doing so would thus result in a deadlock.</p>
 
<p><br/>
<b>Tip</b></p><p>The callback <i>cb</i> may close a pipe for any reason by simply closing <br/> it using nng_pipe_close(). This might be done before the pipe is added to the socket (during NNG_PIPE_EV_ADD_PRE), for example, if the remote peer is not authorized.</p>
 
<p><br/>
<b>Tip</b></p><p>It is possible to register the same <i>cb</i> and <i>arg</i> for different events <br/> by calling this function separately for different values of <i>ev</i>.</p>
 
<p><br/>
<b>Note</b></p><p>This function ignores invalid values for <i>ev</i>.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> does not refer to an open socket.</p> <h2>SEE ALSO</h2>
<p>nng_pipe_close(3), nng_pipe_getopt(3), nng_pipe(5), nng_socket(5), nng(7)</p>
