---
title: "wslay_event_queue_close(3)"
name: "wslay_event_queue_close"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_queue_close/"
description: "wslay_event_queue_close – Queue a close control frame"
---

<p>wslay_event_queue_close – Queue a close control frame</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_queue_close(wslay_event_context_ptr ctx, uint16_t status_code, const uint8_t *reason, size_t reason_length)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_queue_close()</b> queues close control frame. This function is provided just for convenience. <b>wslay_event_queue_msg()</b> can queue a close control frame as well. <i>status_code</i> is the status code of close control frame. <i>reason</i> is the close reason encoded in UTF-8. <i>reason_length</i> is the length of <i>reason</i> in bytes. <i>reason_length</i> must be less than 123 bytes.</p>
<p>If <i>status_code</i> is 0, <i>reason</i> and <i>reason_length</i> is not used and close control frame with zero-length payload will be queued.</p>
<p>This function just queues a message and does not send it. <b>wslay_event_send()</b> function call sends these queued messages.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_queue_close()</b> returns 0 if it succeeds, or returns the following negative error codes:</p> <dl> 
<dt><b>WSLAY_ERR_NO_MORE_MSG</b></dt> 
<dd>Could not queue given message. The one of possible reason is that close control frame has been queued/sent and no further queueing message is not allowed.</dd> 
<dt><b>WSLAY_ERR_INVALID_ARGUMENT</b></dt> 
<dd>The given message is invalid.</dd> 
<dt><b>WSLAY_ERR_NOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>wslay_event_queue_msg()</b>, <b>wslay_event_queue_fragmented_msg()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
