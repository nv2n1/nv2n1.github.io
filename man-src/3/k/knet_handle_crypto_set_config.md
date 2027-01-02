---
title: "knet_handle_crypto_set_config(3)"
name: "knet_handle_crypto_set_config"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_handle_crypto_set_config/"
description: "knet_handle_crypto_set_config – set up packet cryptographic signing & encryption"
---

<p>knet_handle_crypto_set_config – set up packet cryptographic signing &amp; encryption</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_handle_crypto_set_config(
    knet_handle_t                    knet_h,
    struct knet_handle_crypto_cfg   *knet_handle_crypto_cfg,
    uint8_t                          config_num
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_handle_crypto_set_config</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>knet_handle_crypto_cfg - pointer to a knet_handle_crypto_cfg structure</p>
<p>crypto_model should contain the model name. Currently only &quot;openssl&quot; and &quot;nss&quot; are supported. Setting to &quot;none&quot; will disable crypto.</p>
<p>crypto_cipher_type should contain the cipher algo name. It can be set to &quot;none&quot; to disable encryption. Currently supported by &quot;nss&quot; model: &quot;aes128&quot;, &quot;aes192&quot; and &quot;aes256&quot;. &quot;openssl&quot; model supports more modes and it strictly depends on the openssl build. See: EVP_get_cipherbyname openssl API call for details.</p>
<p>crypto_hash_type should contain the hashing algo name. It can be set to &quot;none&quot; to disable hashing. Currently supported by &quot;nss&quot; model: &quot;md5&quot;, &quot;sha1&quot;, &quot;sha256&quot;, &quot;sha384&quot; and &quot;sha512&quot;. &quot;openssl&quot; model supports more modes and it strictly depends on the openssl build. See: EVP_get_digestbyname openssl API call for details.</p>
<p>private_key will contain the private shared key. It has to be at least KNET_MIN_KEY_LEN long.</p>
<p>private_key_len length of the provided private_key.</p>
<p>config_num - knet supports 2 concurrent sets of crypto configurations, to allow runtime change of crypto config and keys. On RX both configurations will be used sequentially in an attempt to decrypt/validate a packet (when 2 are available). Note that this might slow down performance during a reconfiguration. See also knet_handle_crypto_rx_clear_traffic(3) to enable / disable processing of clear (unencrypted) traffic. For TX, the user needs to specify which configuration to use via knet_handle_crypto_use_config(3). config_num accepts 0, 1 or 2 as the value. 0 should be used when all crypto is being disabled. Calling knet_handle_crypto_set_config(3) twice with the same config_num will REPLACE the configuration and NOT activate the second key. If the configuration is currently in use EBUSY will be returned. See also knet_handle_crypto_use_config(3). The correct sequence to perform a runtime rekey / reconfiguration is:knet_handle_crypto_set_config(..., 1). -&gt; first time config, will use config1</p>
<p>knet_handle_crypto_use_config(..., 1). -&gt; switch TX to config 1</p>
<p>knet_handle_crypto_set_config(..., 2). -&gt; install config2 and use it only for RX</p>
<p>knet_handle_crypto_use_config(..., 2). -&gt; switch TX to config 2</p>
<p>knet_handle_crypto_set_config(..., 1). -&gt; with a &quot;none&quot;/&quot;none&quot;/&quot;none&quot; configuration to release the resources previously allocated The application is responsible for synchronizing calls on the nodes to make sure the new config is in place before switching the TX configuration. Failure to do so will result in knet being unable to talk to some of the nodes.</p>
<p>Implementation notes/current limitations:enabling crypto, will increase latency as packets have to processed.</p>
<p>enabling crypto might reduce the overall throughtput due to crypto data overhead.</p>
<p>private/public key encryption/hashing is not currently planned.</p>
<p>crypto key must be the same for all hosts in the same knet instance / configX.</p>
<p>it is safe to call knet_handle_crypto_set_config multiple times at runtime. The last config will be used. IMPORTANT: a call to knet_handle_crypto_set_config can fail due to: 1) failure to obtain locking 2) errors to initializing the crypto level. This can happen even in subsequent calls to knet_handle_crypto_set_config(3). A failure in crypto init will restore the previous crypto configuration if any.</p> <h2>STRUCTURES</h2>
<pre>Structure passed into knet_handle_set_crypto_config() to determine the crypto options to use for the current communications handle 
<b></b>
<b>struct knet_handle_crypto_cfg {</b>
<b></b>
<b></b>
<b>    </b><b>char           </b><b></b><i>crypto_model[16]</i><b>;</b>               /* Model to use. nss, openssl, etc */
<b></b>
<b>    </b><b>char           </b><b></b><i>crypto_cipher_type[16]</i><b>;</b>         /* Cipher type name for encryption. aes 256 etc */
<b></b>
<b>    </b><b>char           </b><b></b><i>crypto_hash_type[16]</i><b>;</b>           /* Hash type for digest. sha512 etc */
<b></b>
<b>    </b><b>unsigned char  </b><b></b><i>private_key[KNET_MAX_KEY_LEN]</i><b>;</b>  /* Private key */
<b></b>
<b>    </b><b>unsigned int   </b><b></b><i>private_key_len</i><b>;</b>                /* Length of private key */
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>knet_handle_crypto_set_config returns:</p>
<p><b>0 </b>on success</p>
<p><b>-1 </b>on error and errno is set.</p>
<p><b>-2 </b>on crypto subsystem initialization error. No errno is provided at the moment (yet).</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_link_get_status</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
