---
title: "wslay_event_get_close_sent(3)"
name: "wslay_event_get_close_sent"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_get_close_sent/"
description: "wslay_event_get_close_sent – Query whether a close control frame has been sent"
---

<p>wslay_event_get_close_sent – Query whether a close control frame has been sent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_get_close_sent(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_get_close_sent()</b> returns 1 if a close control frame has been sent to peer, or returns 0.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_get_close_sent()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
