---
title: "wslay_event_config_set_max_recv_msg_length(3)"
name: "wslay_event_config_set_max_recv_msg_length"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_config_set_max_recv_msg_length/"
description: "wslay_event_config_set_max_recv_msg_length – Set maximum length of a message that can be received"
---

<p>wslay_event_config_set_max_recv_msg_length – Set maximum length of a message that can be received</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_config_set_max_recv_msg_length(wslay_event_context_ptr ctx, uint64_t val)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_config_set_max_recv_msg_length()</b> sets maximum length of a message that can be received. The length of message is checked by <b>wslay_event_recv()</b> function. If the length of a message is larger than this value, reading operation is disabled (same effect with <b>wslay_event_shutdown_read()</b> call) and close control frame with <b>WSLAY_CODE_MESSAGE_TOO_BIG</b> is queued. If buffering for non-control frames is disabled, the library checks each frame payload length and does not check length of entire message.</p>
<p>The default value is <b>(1u &lt;&lt; 31)-1</b>.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_recv()</b>, <b>wslay_event_shutdown_read()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
