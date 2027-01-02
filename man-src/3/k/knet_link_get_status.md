---
title: "knet_link_get_status(3)"
name: "knet_link_get_status"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_link_get_status/"
description: "knet_link_get_status – Get the status (and statistics) for a link."
---

<p>knet_link_get_status – Get the status (and statistics) for a link.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_link_get_status(
    knet_handle_t              knet_h,
    knet_node_id_t             host_id,
    uint8_t                    link_id,
    struct knet_link_status   *status,
    size_t                     struct_size
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_link_get_status</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>host_id - see knet_host_add(3)</p>
<p>link_id - see knet_link_set_config(3)</p>
<p>status - pointer to knet_link_status struct</p>
<p>struct_size - max size of knet_link_status - allows library to add fields without ABI change. Returned structure will be truncated to this length and .size member indicates the full size.</p> <h2>STRUCTURES</h2>
<pre>Status of a knet link as returned from knet_link_get_status() 
<b></b>
<b>struct knet_link_status {</b>
<b></b>
<b></b>
<b></b>    /*
     * Size of the structure for ABI checking, set this to
     * sizeof(knet_link_status) before calling knet_link_get_status()
     */
    <b>size_t              </b><i>size</i>;
<b></b>
<b>    </b><b>char                </b><b></b><i>src_ipaddr[KNET_MAX_HOST_LEN]</i><b>;</b>  /* Local IP address as a string */
<b></b>
<b>    </b><b>char                </b><b></b><i>src_port[KNET_MAX_PORT_LEN]</i><b>;</b>    /* Local IP port as a string */
<b></b>
<b>    </b><b>char                </b><b></b><i>dst_ipaddr[KNET_MAX_HOST_LEN]</i><b>;</b>  /* Remote IP address as a string */
<b></b>
<b>    </b><b>char                </b><b></b><i>dst_port[KNET_MAX_PORT_LEN]</i><b>;</b>    /* Remote IP port as a string */
<b></b>
<b>    </b><b>uint8_t             </b><b></b><i>enabled</i><b>;</b>                        /* Link is configured and admin enabled for traffic */
<b></b>
<b>    </b><b>uint8_t             </b><b></b><i>connected</i><b>;</b>                      /* Link is connected for data (local view) */
<b></b>
<b>    </b><b>uint8_t             </b><b></b><i>dynconnected</i><b>;</b>                   /* Link has been activated by remote dynip */
<b></b>
<b>    </b><b>unsigned long long  </b><b></b><i>latency</i><b>;</b>                        /* average latency computed by fix/exp */
<b></b>
<b>    </b><b>struct timespec     </b><b></b><i>pong_last</i><b>;</b>                      /* Timestamp of the past pong received */
<b></b>
<b>    </b><b>unsigned int        </b><b></b><i>mtu</i><b>;</b>                            /* Currently detected MTU on this link */
<b></b>
<b></b>    /*
     * Contains the size of the IP protocol, knet headers and crypto headers
     * (if configured). This value is filled in ONLY after the first PMTUd run on
     * that given link, and can change if link configuration or crypto configuration
     * changes at runtime. WARNING: in general mtu + proto_overhead might or might not
     * match the output of ifconfig mtu due to crypto requirements to pad packets to
     * some specific boundaries.
     */
    <b>unsigned int        </b><i>proto_overhead</i>;
<b></b>
<b>    </b><b>struct              </b><b></b><i>stats</i><b>;</b>                          /* Link statistics */
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>knet_link_get_status returns 0 on success -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
