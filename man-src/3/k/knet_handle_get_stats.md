---
title: "knet_handle_get_stats(3)"
name: "knet_handle_get_stats"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_handle_get_stats/"
description: "knet_handle_get_stats – Get statistics for compression & crypto."
---

<p>knet_handle_get_stats – Get statistics for compression &amp; crypto.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_handle_get_stats(
    knet_handle_t               knet_h,
    struct knet_handle_stats   *stats,
    size_t                      struct_size
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_handle_get_stats</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>knet_handle_stats pointer to a knet_handle_stats structure</p>
<p>struct_size size of knet_handle_stats structure to allow for backwards compatibility. libknet will only copy this much data into the stats structure so that older callers will not get overflowed if new fields are added.</p> <h2>STRUCTURES</h2>
<pre>Detailed stats for this knet handle as returned by knet_handle_get_stats() 
<b></b>
<b>struct knet_handle_stats {</b>
<b></b>
<b></b>
<b></b>    /*
     * Size of the structure. set this to sizeof(struct knet_handle_stats)
     * before calling
     */
    <b>size_t    </b><i>size</i>;
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>tx_uncompressed_packets</i><b>;</b>       /* Number of uncompressed packets sent */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>tx_compressed_packets</i><b>;</b>         /* Number of compressed packets sent */
<b></b>
<b></b>    /*
     * Number of bytes sent (as if uncompressed, ie actual data bytes)
     */
    <b>uint64_t  </b><i>tx_compressed_original_bytes</i>;
<b></b>
<b></b>    /*
     * Number of bytes sent on the wire after compression
     */
    <b>uint64_t  </b><i>tx_compressed_size_bytes</i>;
<b></b>
<b></b>    /*
     * Average(mean) time take to compress transmitted packets
     */
    <b>uint64_t  </b><i>tx_compress_time_ave</i>;
<b></b>
<b></b>    /*
     * Minimum time taken to compress transmitted packets
     */
    <b>uint64_t  </b><i>tx_compress_time_min</i>;
<b></b>
<b></b>    /*
     * Maximum time taken to compress transmitted packets
     */
    <b>uint64_t  </b><i>tx_compress_time_max</i>;
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>rx_compressed_packets</i><b>;</b>         /* Number of compressed packets received */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>rx_compressed_original_bytes</i><b>;</b>  /* Number of bytes received - after decompression */
<b></b>
<b></b>    /*
     * Number of compressed bytes received before decompression
     */
    <b>uint64_t  </b><i>rx_compressed_size_bytes</i>;
<b></b>
<b></b>    /*
     * Average(mean) time take to decompress received packets
     */
    <b>uint64_t  </b><i>rx_compress_time_ave</i>;
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>rx_compress_time_min</i><b>;</b>          /* Minimum time take to decompress received packets */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>rx_compress_time_max</i><b>;</b>          /* Maximum time take to decompress received packets */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>tx_crypt_packets</i><b>;</b>              /* Number of encrypted packets sent */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>tx_crypt_byte_overhead</i><b>;</b>        /* Cumulative byte overhead of encrypted traffic */
<b></b>
<b></b>    /*
     * Average(mean) time take to encrypt packets in usecs
     */
    <b>uint64_t  </b><i>tx_crypt_time_ave</i>;
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>tx_crypt_time_min</i><b>;</b>             /* Minimum time take to encrypto packets in usecs */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>tx_crypt_time_max</i><b>;</b>             /* Maximum time take to encrypto packets in usecs */
<b></b>
<b>    </b><b>uint64_t  </b><b></b><i>rx_crypt_packets</i><b>;</b>              /* Number of encrypted packets received */
<b></b>
<b></b>    /*
     * Average(mean) time take to decrypt received packets
     */
    <b>uint64_t  </b><i>rx_crypt_time_ave</i>;
<b></b>
<b></b>    /*
     * Minimum time take to decrypt received packets in usecs
     */
    <b>uint64_t  </b><i>rx_crypt_time_min</i>;
<b></b>
<b></b>    /*
     * Maximum time take to decrypt received packets in usecs
     */
    <b>uint64_t  </b><i>rx_crypt_time_max</i>;
};
<i></i></pre> <h2>RETURN VALUE</h2>
<p>0 on success -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_link_get_status</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
