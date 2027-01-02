---
title: "knet_link_add_acl(3)"
name: "knet_link_add_acl"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_link_add_acl/"
description: "knet_link_add_acl – Add access list entry to an open link."
---

<p>knet_link_add_acl – Add access list entry to an open link.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_link_add_acl(
    knet_handle_t              knet_h,
    knet_node_id_t             host_id,
    uint8_t                    link_id,
    struct sockaddr_storage   *ss1,
    struct sockaddr_storage   *ss2,
    check_type_t               type,
    check_acceptreject_t       acceptreject
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_link_add_acl</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>host_id - see knet_host_add(3)</p>
<p>link_id - see knet_link_set_config(3)</p>
<p>ss1 / ss2 / type / acceptreject - see typedef definitions for details</p>
<p>IMPORTANT: the order in which access lists are added is critical and it is left to the user to add them in the right order. knet will not attempt to logically sort them.</p>
<p>For example: 1 - accept from 10.0.0.0/8 2 - reject from 10.0.0.1/32</p>
<p>is not the same as:</p>
<p>1 - reject from 10.0.0.1/32 2 - accept from 10.0.0.0/8</p>
<p>In the first example, rule number 2 will never match because packets from 10.0.0.1 will be accepted by rule number 1.</p> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum check_type_t {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>CHECK_TYPE_ADDRESS</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>CHECK_TYPE_MASK</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>CHECK_TYPE_RANGE</i><b>;</b>
<b>};</b>
<b></b><i></i></pre>

<pre><b></b>
<b>enum check_acceptreject_t {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>CHECK_ACCEPT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>CHECK_REJECT</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>knet_link_add_acl returns 0 on success. -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_link_get_status</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
