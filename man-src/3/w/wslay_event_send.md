---
title: "wslay_event_send(3)"
name: "wslay_event_send"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_send/"
description: "wslay_event_send – Send any pending messages"
---

<p>wslay_event_send – Send any pending messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_send(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_send()</b> sends queued messages to peer. When sending a message, it uses <b>wslay_event_send_callback</b> function. Single call of <b>wslay_event_send()</b> sends multiple messages until <b>wslay_event_send_callback</b> sets error code <b>WSLAY_ERR_WOULDBLOCK</b>.</p>
<p>If <i>ctx</i> is initialized for WebSocket client use, <b>wslay_event_send()</b> uses <b>wslay_event_genmask_callback</b> to get new mask key.</p>
<p>When a message queued using <b>wslay_event_queue_fragmented_msg()</b> is sent, <b>wslay_event_send()</b> invokes <b>wslay_event_fragmented_msg_callback</b> for that message.</p>
<p>After close control frame is sent, this function calls <b>wslay_event_set_write_enabled()</b> with second argument 0 to disable further transmission to peer.</p>
<p>If there are any pending messages, <b>wslay_event_want_write()</b> returns 1, otherwise returns 0.</p>
<p>In case of a fatal error which leads to negative return code, this function calls <b>wslay_event_set_write_enabled()</b> with second argument 0 to disable further transmission to peer.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_send()</b> returns 0 if it succeeds, or one of the following negative error codes:</p> <dl> 
<dt><b>WSLAY_ERR_CALLBACK_FAILURE</b></dt> 
<dd>User defined callback function is failed.</dd>
</dl><dl> 
<dt><b>WSLAY_ERR_NOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl><p>When negative error code is returned, application must not make any further call of <b>wslay_event_send()</b> and must close WebSocket connection.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_queue_fragmented_msg()</b>, <b>wslay_event_set_write_enabled()</b>, <b>wslay_event_want_write()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
