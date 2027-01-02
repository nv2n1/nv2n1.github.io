---
title: "wslay_event_shutdown_write(3)"
name: "wslay_event_shutdown_write"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_shutdown_write/"
description: "wslay_event_shutdown_write – Disable write operation"
---

<p>wslay_event_shutdown_write – Disable write operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_shutdown_write(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_shutdown_write()</b> prevents the event-based API context from sending any further data to peer.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_get_write_enabled()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
