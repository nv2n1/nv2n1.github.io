---
title: "wslay_event_config_set_no_buffering(3)"
name: "wslay_event_config_set_no_buffering"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_config_set_no_buffering/"
description: "wslay_event_config_set_no_buffering – Enable or disable buffering of an entire message for non-control frames"
---

<p>wslay_event_config_set_no_buffering – Enable or disable buffering of an entire message for non-control frames</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_config_set_no_buffering(wslay_event_context_ptr ctx, int val)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_config_set_no_buffering()</b> enables or disables buffering of an entire message for non-control frames. If <i>val</i> is 0, buffering is enabled. Otherwise, buffering is disabled. If <b>wslay_event_on_msg_recv_callback</b> is invoked when buffering is disabled, the <i>msg_length</i> member of <i>struct wslay_event_on_msg_recv_arg</i> is set to 0.</p>
<p>The control frames are always buffered regardless of this function call.</p>
<p>This function must not be used after the first invocation of <b>wslay_event_recv()</b> function.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_recv()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
