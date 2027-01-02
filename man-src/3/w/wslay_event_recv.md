---
title: "wslay_event_recv(3)"
name: "wslay_event_recv"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_recv/"
description: "wslay_event_recv – Receive messages"
---

<p>wslay_event_recv – Receive messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_recv(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_recv()</b> receives messages from peer. When receiving messages, it uses <b>wslay_event_recv_callback</b> function. Single call of this function receives multiple messages until <b>wslay_event_recv_callback</b> function sets error code <b>WSLAY_ERR_WOULDBLOCK</b>.</p>
<p><b>wslay_event_recv()</b> calls following callback functions for their own event (See <b>wslay_event_context_server_init()</b> or <b>wslay_event_context_client_init()</b> for the details of each callbacks).</p> <dl> 
<dt><b><b>wslay_event_on_frame_recv_start_callback</b></b></dt> 
<dd>Called when a new frame starts to be received.</dd> 
<dt><b><b>wslay_event_on_frame_recv_start_callback</b></b></dt> 
<dd>Called when a new frame starts to be received.</dd> 
<dt><b><b>wslay_event_on_frame_recv_chunk_callback</b></b></dt> 
<dd>Called when a chunk of frame payload is received.</dd> 
<dt><b><b>wslay_event_on_frame_recv_end_callback</b></b></dt> 
<dd>Called when a frame is completely received.</dd> 
<dt><b><b>wslay_event_on_msg_recv_callback</b></b></dt> 
<dd>Called when a message is completely received.</dd>
</dl><p>When close control frame is received, this function automatically queues close control frame. Also this function calls <b>wslay_event_set_read_enabled()</b> with second argument 0 to disable further read from peer.</p>
<p>When ping control frame is received, this function automatically queues pong control frame.</p>
<p>In case of a fatal error which leads to negative return code, this function calls <b>wslay_event_set_read_enabled()</b> with second argument 0 to disable further read from peer.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_recv()</b> returns 0 if it succeeds, or one of the following negative error codes:</p> <dl> 
<dt><b>WSLAY_ERR_CALLBACK_FAILURE</b></dt> 
<dd>User defined callback function is failed.</dd> 
<dt><b>WSLAY_ERR_NOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl><p>When negative error code is returned, application must not make any further call of <b>wslay_event_recv()</b> and must close WebSocket connection.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_set_read_enabled()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
