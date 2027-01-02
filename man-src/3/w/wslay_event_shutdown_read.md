---
title: "wslay_event_shutdown_read(3)"
name: "wslay_event_shutdown_read"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_shutdown_read/"
description: "wslay_event_shutdown_read – Disable read operation"
---

<p>wslay_event_shutdown_read – Disable read operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_shutdown_read(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_shutdown_read()</b> prevents the event-based API context from reading any further data from peer.</p>
<p>This function may be used with <b>wslay_event_queue_close()</b> if the application detects error in the data received and wants to fail WebSocket connection.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_get_read_enabled()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
