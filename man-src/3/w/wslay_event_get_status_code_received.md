---
title: "wslay_event_get_status_code_received(3)"
name: "wslay_event_get_status_code_received"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_get_status_code_received/"
description: "wslay_event_get_status_code_received – Return status code received in close control frame"
---

<p>wslay_event_get_status_code_received – Return status code received in close control frame</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>uint16_t wslay_event_get_status_code_received(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_get_status_code_received()</b> returns status code received in close control frame. If no close control frame has not been received, returns <b>WSLAY_CODE_ABNORMAL_CLOSURE</b>. If received close control frame has no status code, returns <b>WSLAY_CODE_NO_STATUS_RCVD</b>.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_get_status_code_sent()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
