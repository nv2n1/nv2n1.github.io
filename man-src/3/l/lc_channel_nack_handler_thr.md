---
title: "lc_channel_nack_handler_thr(3)"
name: "lc_channel_nack_handler_thr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_nack_handler_thr/"
description: "lc_channel_nack_handler, lc_channel_nack_handler_thr, lc_channel_nack_add_log – outgoing message logging to handle NACK and replay requests"
---

<p>lc_channel_nack_handler, lc_channel_nack_handler_thr, lc_channel_nack_add_log – outgoing message logging to handle NACK and replay requests</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_channel_nack_handler(lc_channel_t *chan, int n_seconds);
int lc_channel_nack_handler_thr(lc_channel_t *chan, int n_seconds, void *(*nack_thread)(void *));
int lc_channel_nack_add_log(lc_channel_t *chan, const void *buf, size_t len, lc_seq_t seq);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_channel_nack_handler</b>() sets up a per-channel buffer to keep a copy of outgoing messages sent via <b>lc_msg_send</b>() and also starts a new thread (called &quot;nack thread&quot;) to handle any retransmission requests; the outgoing messages are kept for at least <i>n_seconds</i> seconds if there is sufficient free memory to do so. The nack thread listens for messages on a related channel, interprets them as NACK messages, and arranges for retransmission of the corresponding messages. The normal case is that these NACK messages are generated as a result of calling <b>lc_channel_detect_gaps</b>() on the receiver side. A call to <b>lc_channel_free</b>(3) will stop the nack thread if it's running.</p>
<p><b>lc_channel_nack_handler_thr</b>() is similar to <b>lc_channel_nack_handler</b>() except that it specifies a different function to use for the nack thread; it will be called in a new thread with an opened channel and socket where it can receive NACK messages, and another channel it can use to resend packets; currently, there is no alternative thread to use, and this function is only used by the library's tests; however a different nack thread could be provided in future for example to deal with the special case of messages sent from static data, which can be resent without storing recent messages in a memory buffer.</p>
<p><b>lc_channel_nack_add_log</b>() adds a message to the internal memory buffer, making it available for retransmission as a result of a NACK; it is not normally necessary to call this function if all messages are sent using <b>lc_msg_send</b>() however an application which defines its own message format will need to call <b>lc_channel_nack_add_log</b>() with a copy of each message as it goes on the wire, as well as the sequence number it contains, as the library will have no way to find this information in the applicatin's own message format. The application needs to call <b>lc_channel_nack_handler</b>() before using <b>lc_channel_nack_add_log</b>() otherwise the call will not log anything: this could be useful if message logging and NACK request handling is optional, so the application can conditionally call <b>lc_channel_nack_handler</b>() during initialisation, but then unconditionally call <b>lc_channel_nack_add_log</b>() for each message it sends.</p> <h2>RETURN VALUE</h2>
<p><b>lc_channel_nack_handler</b>() and <b>lc_channel_nack_handler_thr</b>() return 0 on success, and -1 to indicate an error, setting the global variable <i>errno</i> to an appropriate code, most likely <b>ENOMEM</b> to indicate that there was insufficient memory to set up the required data structures.</p>
<p>The <b>lc_channel_nack_add_log</b>() function returns 0 on success and -1 to indicate that there was no memory to store the message in its internal buffers, setting <i>errno</i> to the value <b>ENOMEM</b></p> <h2>ERRORS</h2>
<p><b>lc_channel_nack_handler</b>() and <b>lc_channel_nack_handler_thr</b>() can fail with any of the errors the <b>malloc</b>() library function can produce, as well as any errors produces by the <b>lc_channel_sidehash</b>() or <b>lc_socket_new</b>() functions.</p>
<p><b>lc_channel_nack_add_log</b>() can fail with any of the errors the <b>malloc</b>() library function can produce.</p> <h2>EXAMPLE</h2> <h3>Program source</h3>

<pre>lc_ctx_t *lctx;
lc_channel_t *chan;
lctx = lc_ctx_new();
chan = lc_channel_new(lctx, &quot;channel name&quot;);
if (lc_channel_nack_handler(chan, 10) == -1) {
	/* handle this error */
}
/* your program goes here, likely calling lc_msg_send(chan, ...) */
lc_channel_free(chan);
lc_ctx_free(lctx);
</pre> <h2>SEE ALSO</h2>
<p><b>lc_channel_detect_gaps</b>(3), <b>lc_channel_free</b>(3), <b>lc_msg_send</b>(3)</p>
