---
title: "qb_ipcc_verify_dgram_max_msg_size(3)"
name: "qb_ipcc_verify_dgram_max_msg_size"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcc_verify_dgram_max_msg_size/"
description: "qb_ipcc_verify_dgram_max_msg_size – Test kernel dgram socket buffers to verify the largest size up to the max_msg_size value a single msg can be."
---

<p>qb_ipcc_verify_dgram_max_msg_size – Test kernel dgram socket buffers to verify the largest size up to the max_msg_size value a single msg can be.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcc.h&gt;
int32_t qb_ipcc_verify_dgram_max_msg_size(
    size_t  max_msg_size   /* biggest msg size. */
);</code></pre><h2>PARAMS</h2>
<p><b>max_msg_size </b><i>biggest msg size. </i></p> <h2>DESCRIPTION</h2>
<p>Rounds down to the nearest 1k.</p> <h2>RETURN VALUE</h2>
<p>-1 if max size can not be detected, positive value representing the largest single msg up to max_msg_size that can successfully be sent over a unix dgram socket.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcc_send</i>(3), <i>qb_ipcc_sendv_recv</i>(3), <i>qb_ipcc_recv</i>(3), <i>qb_ipcc_event_recv</i>(3), <i>qb_ipcc_connect_async</i>(3), <i>qb_ipcc_fc_enable_max_set</i>(3), <i>qb_ipcc_is_connected</i>(3), <i>qb_ipcc_connect_continue</i>(3), <i>qb_ipcc_auth_get</i>(3), <i>qb_ipcc_sendv</i>(3), <i>qb_ipcc_context_set</i>(3), <i>qb_ipcc_context_get</i>(3), <i>qb_ipcc_get_buffer_size</i>(3), <i>qb_ipcc_connect</i>(3), <i>qb_ipcc_disconnect</i>(3), <i>qb_ipcc_fd_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
