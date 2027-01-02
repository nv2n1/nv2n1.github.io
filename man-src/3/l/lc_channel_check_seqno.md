---
title: "lc_channel_check_seqno(3)"
name: "lc_channel_check_seqno"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_check_seqno/"
description: "lc_channel_detect_gaps, lc_channel_check_seqno – check for missing incoming messages and send NACK messages if required"
---

<p>lc_channel_detect_gaps, lc_channel_check_seqno – check for missing incoming messages and send NACK messages if required</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_channel_detect_gaps(lc_channel_t *chan);
int lc_channel_check_seqno(lc_channel_t *chan, lc_seq_t seq);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_channel_detect_gaps</b>() arranges for a channel to check message sequence numbers of recently received messages and to send NACK messages if it detects gaps. These NACK messages will cause the sender to resend the missing messages, which will then arrive as normal. The application needs to receive messages using <b>lc_msg_recv</b>() or <b>lc_socket_listen</b>() which decode the incoming messages and extract the sequence numbers, and will then automatically detect gaps.</p>
<p><b>lc_channel_check_seqno</b>() compares the sequence number passed to it with the sequence numbers of recent messages and sends NACKs if any are deemed missing: it is necessary to call this if an application uses its own message format, and receives messages using functions other than <b>lc_msg_recv</b>() or <b>lc_socket_listen</b>() because the library will not have the information necessary to extract sequence numbers from messages; however the library will still take care of gap detection and NACK messages. The second argument must be the sequence number from the message as decoded by the application. It is necessary to call <b>lc_channel_detect_gaps</b>() before using <b>lc_channel_check_seqno</b>() otherwise the function will not do anything. This could be useful for example if gap detection and NACKs are optional, and the application will conditionally call <b>lc_channel_detect_gaps</b>() during initialisation, but then can just unconditionally call <b>lc_channel_check_seqno</b>() after decoding each incoming message.</p> <h2>RETURN VALUE</h2>
<p><b>lc_channel_detect_gaps</b>() returns 0 on success, and -1 to indicate an error, setting the global variable <i>errno</i> to an appropriate code, most likely <b>ENOMEM</b> to indicate that there was insufficient memory to set up the required data structures.</p>
<p><b>lc_channel_detect_gaps</b>() returns 0 if the message is new, 1 if it is a duplicate (the sequence number has already been seen) and -1 to indicate an error transmitting a NACK message, setting <i>errno</i> to an appropriate code.</p> <h2>ERRORS</h2>
<p><b>lc_channel_detect_gaps</b>() can fail with any of the errors the <b>malloc</b>() library function can produce, as well as any errors produces by the <b>lc_channel_sidehash</b>() or <b>lc_socket_new</b>() functions.</p>
<p><b>lc_channel_check_seqno</b>() can fail with any of the errors the <b>lc_socket_send</b>() function can produce.</p> <h2>EXAMPLE</h2> <h3>Program source</h3>

<pre>lc_ctx_t *lctx;
lc_channel_t *chan;
lctx = lc_ctx_new();
chan = lc_channel_new(lctx, &quot;channel name&quot;);
if (lc_channel_detect_gaps(chan) == -1) {
	/* handle this error */
}
/* your program goes here, likely calling lc_msg_recv(chan, ...) or lc_socket_listen(...)  */
lc_channel_free(chan);
lc_ctx_free(lctx);
</pre> <h2>SEE ALSO</h2>
<p><b>lc_channel_nack_handler</b>(3), <b>lc_channel_free</b>(3), <b>lc_msg_recv</b>(3), <b>lc_socket_listen</b>(3), <b>lc_socket_send</b>(3)</p>
