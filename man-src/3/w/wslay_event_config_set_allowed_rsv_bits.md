---
title: "wslay_event_config_set_allowed_rsv_bits(3)"
name: "wslay_event_config_set_allowed_rsv_bits"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_config_set_allowed_rsv_bits/"
description: "wslay_event_config_set_allowed_rsv_bits – Set allowed reserved bits"
---

<p>wslay_event_config_set_allowed_rsv_bits – Set allowed reserved bits</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_config_set_allowed_rsv_bits(wslay_event_context_ptr ctx, uint8_t rsv)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_config_set_allowed_rsv_bits()</b> sets a bit mask of allowed reserved bits (RSVs). Currently only permitted values are <b>WSLAY_RSV1_BIT</b> to allow PMCE extension (see <b>RFC 7692</b> &lt;https://datatracker.ietf.org/doc/html/rfc7692.html&gt;) or <b>WSLAY_RSV_NONE</b> to disable.</p>
<p>When bits other than <b>WSLAY_RSV1_BIT</b> is set in <i>rsv</i>, those bits are simply ignored.</p>
<p>The set value is used to check the validity of reserved bits for both transmission and reception of WebSocket frames.</p> <h2>RETURN VALUE</h2>
<p>This function always succeeds, and there is no return value.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_queue_fragmented_msg()</b>, <b>wslay_event_queue_fragmented_msg_ex()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
