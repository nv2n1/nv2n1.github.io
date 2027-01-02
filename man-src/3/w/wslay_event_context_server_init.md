---
title: "wslay_event_context_server_init(3)"
name: "wslay_event_context_server_init"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_context_server_init/"
description: "wslay_event_context_server_init – Initialize an event-based API context"
---

<p>wslay_event_context_server_init – Initialize an event-based API context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_context_server_init(wslay_event_context_ptr *ctx, const struct wslay_event_callbacks *callbacks, void *user_data)</b></dt> 

</dl><dl> 
<dt><b>int wslay_event_context_client_init(wslay_event_context_ptr *ctx, const struct wslay_event_callbacks *callbacks, void *user_data)</b></dt> 

</dl><dl> 
<dt><b>void wslay_event_context_free(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_context_server_init()</b> function initializes an event-based API context for WebSocket server use. <b>wslay_event_context_client_init()</b> function initializes an event-based API context for WebSocket client use. If they return successfully, <i>ctx</i> will point to a structure which holds any necessary resources needed to process WebSocket protocol transfers.</p>
<p><i>callbacks</i> is a pointer to <b>wslay_event_callbacks</b>, which is defined as follows:</p> 
<pre>struct wslay_event_callbacks {
    wslay_event_recv_callback                recv_callback;
    wslay_event_send_callback                send_callback;
    wslay_event_genmask_callback             genmask_callback;
    wslay_event_on_frame_recv_start_callback on_frame_recv_start_callback;
    wslay_event_on_frame_recv_chunk_callback on_frame_recv_chunk_callback;
    wslay_event_on_frame_recv_end_callback   on_frame_recv_end_callback;
    wslay_event_on_msg_recv_callback         on_msg_recv_callback;
};
</pre>
<dl> 
<dt><b>typedef ssize_t (*wslay_event_recv_callback)(wslay_event_context_ptr ctx, uint8_t *buf, size_t len, int flags, void *user_data)</b></dt> 
<dd><i>recv_callback</i> is invoked by <b>wslay_event_recv()</b> when it wants to receive more data from peer. The implementation of this callback function must read data at most <i>len</i> bytes from peer and store them in <i>buf</i> and return the number of bytes read. <i>flags</i> is always 0 in this version. <p>If there is an error, return -1 and set error code <b>WSLAY_ERR_CALLBACK_FAILURE</b> using <b>wslay_event_set_error()</b>. Wslay event-based API on the whole assumes non-blocking I/O. If the cause of error is <b>EAGAIN</b> or <b>EWOULDBLOCK</b>, set <b>WSLAY_ERR_WOULDBLOCK</b> instead. This is important because it tells <b>wslay_event_recv()</b> to stop receiving further data and return.</p> </dd>
</dl><dl> 
<dt><b>typedef ssize_t (*wslay_event_send_callback)(wslay_event_context_ptr ctx, const uint8_t *data, size_t len, int flags, void *user_data)</b></dt> 
<dd><i>send_callback</i> is invoked by <b>wslay_event_send()</b> when it wants to send more data to peer. The implementation of this callback function must send data at most <i>len</i> bytes to peer and return the number of bytes sent. <i>flags</i> is the bitwise OR of zero or more of the following flag:</dd>
</dl> <dl> 
<dt><b><b>WSLAY_MSG_MORE</b></b></dt> 
<dd>There is more data to send</dd>
</dl>
<p>It provides some hints to tune performance and behaviour.</p>
<p>If there is an error, return -1 and set error code <b>WSLAY_ERR_CALLBACK_FAILURE</b> using <b>wslay_event_set_error()</b>. Wslay event-based API on the whole assumes non-blocking I/O. If the cause of error is <b>EAGAIN</b> or <b>EWOULDBLOCK</b>, set <b>WSLAY_ERR_WOULDBLOCK</b> instead. This is important because it tells <b>wslay_event_send()</b> to stop sending data and return.</p><dl> 
<dt><b>typedef int (*wslay_event_genmask_callback)(wslay_event_context_ptr ctx, uint8_t *buf, size_t len, void *user_data)</b></dt> 
<dd><i>genmask_callback</i> is invoked by <b>wslay_event_send()</b> when it wants new mask key. As described in RFC6455, only the traffic from WebSocket client is masked, so this callback function is only needed if an event-based API is initialized for WebSocket client use. The implementation of this callback function must fill exactly <i>len</i> bytes of data in <i>buf</i> and return 0 on success. If there is an error, return -1 and set error code <b>WSLAY_ERR_CALLBACK_FAILURE</b> using <b>wslay_event_set_error()</b>.</dd>
</dl><dl> 
<dt><b>typedef void (*wslay_event_on_frame_recv_start_callback)(wslay_event_context_ptr ctx, const struct wslay_event_on_frame_recv_start_arg *arg, void *user_data)</b></dt> 
<dd><i>on_frame_recv_start_callback</i> is invoked by <b>wslay_event_recv()</b> when a new frame starts to be received. This callback function is only invoked once for each frame. <b>wslay_event_on_frame_recv_start_arg</b> is defined as follows:</dd>
</dl> 
<pre>struct wslay_event_on_frame_recv_start_arg {
    uint8_t  fin;
    uint8_t  rsv;
    uint8_t  opcode;
    uint64_t payload_length;
};
</pre>
<p><i>fin</i>, <i>rsv</i> and <i>opcode</i> is fin bit and reserved bits and opcode of a frame. <i>payload_length</i> is a payload length of a frame.</p><dl> 
<dt><b>typedef void (*wslay_event_on_frame_recv_chunk_callback)(wslay_event_context_ptr ctx, const struct wslay_event_on_frame_recv_chunk_arg *arg, void *user_data)</b></dt> 
<dd><i>on_frame_recv_chunk_callback</i> is invoked by <b>wslay_event_recv()</b> when a chunk of frame payload is received. <b>wslay_event_on_frame_recv_chunk_arg</b> is defined as follows:</dd>
</dl> 
<pre>struct wslay_event_on_frame_recv_chunk_arg {
    const uint8_t *data;
    size_t         data_length;
};
</pre>
<p><i>data</i> points to a chunk of payload data. <i>data_length</i> is the length of a chunk.</p><dl> 
<dt><b>typedef void (*wslay_event_on_frame_recv_end_callback)(wslay_event_context_ptr ctx, void *user_data)</b></dt> 
<dd><i>on_frame_recv_end_callback</i> is invoked by <b>wslay_event_recv()</b> when a frame is completely received.</dd>
</dl><dl> 
<dt><b>typedef void (*wslay_event_on_msg_recv_callback)(wslay_event_context_ptr ctx, const struct wslay_event_on_msg_recv_arg *arg, void *user_data)</b></dt> 
<dd><i>on_msg_recv_callback</i> is invoked by <b>wslay_event_recv()</b> when a message is completely received. <b>wslay_event_on_msg_recv_arg</b> is defined as follows:</dd>
</dl> 
<pre>struct wslay_event_on_msg_recv_arg {
    uint8_t        rsv;
    uint8_t        opcode;
    const uint8_t *msg;
    size_t         msg_length;
    uint16_t       status_code;
};
</pre>
<p>The <i>rsv</i> member and the <i>opcode</i> member are reserved bits and opcode of received message respectively. The <i>rsv</i> member is constructed as follows:</p> 
<pre>rsv = (RSV1 &lt;&lt; 2) | (RSV2 &lt;&lt; 1) | RSV3
</pre>
<p>The <i>msg</i> member points to the message of the received message. The <i>msg_length</i> member is the length of message. If a message is close control frame, in other words, <b>opcode == WSLAY_CONNECTION_CLOSE</b>, <i>status_code</i> is set to the status code in the close control frame. If no status code is included in the close control frame, <i>status_code</i> set to 0.</p><p><i>user_data</i> is an arbitrary pointer, which is directly passed to each callback functions as <i>user_data</i> argument.</p>
<p>When initialized event-based API context <i>ctx</i> is no longer used, use <b>wslay_event_context_free()</b> to free any resources allocated for <i>ctx</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_context_server_init()</b> and <b>wslay_event_context_client_init()</b> returns 0 if it succeeds, or one of the following negative error codes:</p> <dl> 
<dt><b>WSLAY_ERR_NOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>wslay_event_send()</b>, <b>wslay_event_recv()</b>, <b>wslay_event_set_error()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
