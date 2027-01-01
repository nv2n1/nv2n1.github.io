---
title: "qb_ipcc_fc_enable_max_set(3)"
name: "qb_ipcc_fc_enable_max_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcc_fc_enable_max_set/"
description: "qb_ipcc_fc_enable_max_set – Set the maximum allowable flowcontrol value."
---

<p>qb_ipcc_fc_enable_max_set – Set the maximum allowable flowcontrol value.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcc.h&gt;
int32_t qb_ipcc_fc_enable_max_set(
    qb_ipcc_connection_t   *c,    /* connection instance */
    uint32_t                max   /* the max allowable flowcontrol value (1 or 2) */
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>
<p><b>max </b><i>the max allowable flowcontrol value (1 or 2) </i></p>  <h2>NOTE</h2>
<p>the default is 1</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcc_send</i>(3), <i>qb_ipcc_sendv_recv</i>(3), <i>qb_ipcc_recv</i>(3), <i>qb_ipcc_event_recv</i>(3), <i>qb_ipcc_connect_async</i>(3), <i>qb_ipcc_is_connected</i>(3), <i>qb_ipcc_connect_continue</i>(3), <i>qb_ipcc_auth_get</i>(3), <i>qb_ipcc_sendv</i>(3), <i>qb_ipcc_context_set</i>(3), <i>qb_ipcc_context_get</i>(3), <i>qb_ipcc_verify_dgram_max_msg_size</i>(3), <i>qb_ipcc_get_buffer_size</i>(3), <i>qb_ipcc_connect</i>(3), <i>qb_ipcc_disconnect</i>(3), <i>qb_ipcc_fd_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
