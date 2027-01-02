---
title: "wslay_event_get_queued_msg_length(3)"
name: "wslay_event_get_queued_msg_length"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_get_queued_msg_length/"
description: "wslay_event_get_queued_msg_length – Get the sum of queued message length"
---

<p>wslay_event_get_queued_msg_length – Get the sum of queued message length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>size_t wslay_event_get_queued_msg_length(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_get_queued_msg_length()</b> returns the sum of queued message length. It only counts the message length queued using <b>wslay_event_queue_msg()</b> or <b>wslay_event_queue_close()</b>.</p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
