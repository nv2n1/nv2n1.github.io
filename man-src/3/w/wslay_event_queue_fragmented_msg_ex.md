---
title: "wslay_event_queue_fragmented_msg_ex(3)"
name: "wslay_event_queue_fragmented_msg_ex"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_queue_fragmented_msg_ex/"
description: "wslay_event_queue_fragmented_msg_ex – Queue a fragmented message for future transmission"
---

<p>wslay_event_queue_fragmented_msg_ex – Queue a fragmented message for future transmission</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_queue_fragmented_msg(wslay_event_context_ptr ctx, const struct wslay_event_fragmented_msg *arg)</b></dt> 

</dl><dl> 
<dt><b>int wslay_event_queue_fragmented_msg_ex(wslay_event_context_ptr ctx, const struct wslay_event_fragmented_msg *arg, uint8_t rsv)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_queue_fragmented_msg()</b> and <b>wslay_event_queue_fragmented_msg_ex()</b> queue a fragmented message specified in <i>arg</i>. The <i>struct wslay_event_fragmented_msg</i> is defined as:</p> 
<pre>union wslay_event_msg_source {
    int   fd;
    void *data;
};
struct wslay_event_fragmented_msg {
    uint8_t                             opcode;
    union wslay_event_msg_source        source;
    wslay_event_fragmented_msg_callback read_callback;
};
</pre>
<dl> 
<dt><b>typedef ssize_t (*wslay_event_fragmented_msg_callback)(wslay_event_context_ptr ctx, uint8_t *buf, size_t len, const union wslay_event_msg_source *source, int *eof, void *user_data)</b></dt> 

</dl><p>The <i>opcode</i> member is the opcode of the message. The <i>source</i> member is an union and normally it contains a &quot;source&quot; to generate message data. The <i>read_callback</i> is a callback function called by <b>wslay_event_send()</b> to read message data from <i>source</i>. The implementation of <b>wslay_event_fragmented_msg_callback</b> must store at most <i>len</i> bytes of data to <i>buf</i> and return the number of stored bytes. If all data is read (i.e., EOF), set <i>*eof</i> to 1. If no data can be generated at the moment, return 0. If there is an error, return -1 and set error code <b>WSLAY_ERR_CALLBACK_FAILURE</b> using <b>wslay_event_set_error()</b>.</p>
<p>This function supports non-control messages only. For control frames, use <b>wslay_event_queue_msg()</b> or <b>wslay_event_queue_close()</b>.</p>
<p>This function just queues a message and does not send it. <b>wslay_event_send()</b> function call sends these queued messages.</p>
<p><b>wslay_event_queue_fragmented_msg_ex()</b> additionally accepts <i>rsv</i> parameter, which is a reserved bits to send. To set reserved bits, use macro <b>WSLAY_RSV1_BIT</b>, <b>WSLAY_RSV2_BIT</b>, and <b>WSLAY_RSV3_BIT</b>. See <b>wslay_event_config_set_allowed_rsv_bits()</b> to see the allowed reserved bits to set.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_queue_fragmented_msg()</b> and <b>wslay_event_queue_fragmented_msg_ex()</b> return 0 if it succeeds, or returns the following negative error codes:</p> <dl> 
<dt><b>WSLAY_ERR_NO_MORE_MSG</b></dt> 
<dd>Could not queue given message. The one of possible reason is that close control frame has been queued/sent and no further queueing message is not allowed.</dd> 
<dt><b>WSLAY_ERR_INVALID_ARGUMENT</b></dt> 
<dd>The given message is invalid; or bit is set in <i>rsv</i> which is not allowed (see <b>wslay_event_config_set_allowed_rsv_bits()</b>).</dd> 
<dt><b>WSLAY_ERR_NOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>wslay_event_queue_msg()</b>, <b>wslay_event_queue_msg_ex()</b>, <b>wslay_event_queue_close()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
