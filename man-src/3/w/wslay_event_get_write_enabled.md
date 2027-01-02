---
title: "wslay_event_get_write_enabled(3)"
name: "wslay_event_get_write_enabled"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_get_write_enabled/"
description: "wslay_event_get_write_enabled – Query whether the event-based API context allows write operation"
---

<p>wslay_event_get_write_enabled – Query whether the event-based API context allows write operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_get_write_enabled(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_get_write_enabled()</b> returns 1 if the event-based API context allows write operation, or return 0.</p>
<p>After <b>wslay_event_shutdown_write()</b> is called, <b>wslay_event_get_write_enabled()</b> returns 0.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_shutdown_write()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
