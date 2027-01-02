---
title: "wslay_event_queue_msg_ex(3)"
name: "wslay_event_queue_msg_ex"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_queue_msg_ex/"
description: "wslay_event_queue_msg_ex – Queue a message for future transmission"
---

<p>wslay_event_queue_msg_ex – Queue a message for future transmission</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_queue_msg(wslay_event_context_ptr ctx, const struct wslay_event_msg *arg)</b></dt> 

</dl><dl> 
<dt><b>int wslay_event_queue_msg_ex(wslay_event_context_ptr ctx, const struct wslay_event_msg *arg, uint8_t rsv)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_queue_msg()</b> and <b>wslay_event_queue_msg_ex()</b> queue message specified in <i>arg</i>. The <i>struct wslay_event_msg</i> is defined as:</p> 
<pre>struct wslay_event_msg {
    uint8_t        opcode;
    const uint8_t *msg;
    size_t         msg_length;
};
</pre>
<p>The <i>opcode</i> member is opcode of the message. The <i>msg</i> member is the pointer to the message data. The <i>msg_length</i> member is the length of message data.</p>
<p>This function supports both control and non-control messages and the given message is sent without fragmentation. If fragmentation is needed, use <b>wslay_event_queue_fragmented_msg()</b> function instead.</p>
<p>This function makes a copy of <i>msg</i> of length <i>msg_length</i>.</p>
<p>This function just queues a message and does not send it. <b>wslay_event_send()</b> function call sends these queued messages.</p>
<p><b>wslay_event_queue_msg_ex()</b> additionally accepts <i>rsv</i> parameter, which is a reserved bits to send. To set reserved bits, use macro <b>WSLAY_RSV1_BIT</b>, <b>WSLAY_RSV2_BIT</b>, and <b>WSLAY_RSV3_BIT</b>. See <b>wslay_event_config_set_allowed_rsv_bits()</b> to see the allowed reserved bits to set.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_queue_msg()</b> and <b>wslay_event_queue_msg_ex()</b> return 0 if it succeeds, or returns the following negative error codes:</p> <dl> 
<dt><b>WSLAY_ERR_NO_MORE_MSG</b></dt> 
<dd>Could not queue given message. The one of possible reason is that close control frame has been queued/sent and no further queueing message is not allowed.</dd> 
<dt><b>WSLAY_ERR_INVALID_ARGUMENT</b></dt> 
<dd>The given message is invalid; or RSV1 is set for control frame; or bit is set in <i>rsv</i> which is not allowed (see <b>wslay_event_config_set_allowed_rsv_bits()</b>).</dd> 
<dt><b>WSLAY_ERR_NOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>wslay_event_queue_fragmented_msg()</b>, <b>wslay_event_queue_fragmented_msg_ex()</b>, <b>wslay_event_queue_close()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
