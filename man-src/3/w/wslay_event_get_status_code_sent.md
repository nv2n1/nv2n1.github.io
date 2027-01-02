---
title: "wslay_event_get_status_code_sent(3)"
name: "wslay_event_get_status_code_sent"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_get_status_code_sent/"
description: "wslay_event_get_status_code_sent – Return status code sent in close control frame"
---

<p>wslay_event_get_status_code_sent – Return status code sent in close control frame</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>uint16_t wslay_event_get_status_code_sent(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_get_status_code_sent()</b> returns status code sent in close control frame. If no close control frame has not been sent, returns <b>WSLAY_CODE_ABNORMAL_CLOSURE</b>. If sent close control frame has no status code, returns <b>WSLAY_CODE_NO_STATUS_RCVD</b>.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_get_status_code_received()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
