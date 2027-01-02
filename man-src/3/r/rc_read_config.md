---
title: "rc_read_config(3)"
name: "rc_read_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rc_read_config/"
description: "rc_read_config –"
---

<p>rc_read_config –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;radcli/radcli.h&gt;
rc_handle * rc_read_config(
    char const  *filename
);</code></pre><h2>DESCRIPTION</h2>
<p>Read the global config file</p>
<p>This function will load the provided configuration file, and any other files such as the dictionary. This is the most common mode of use of this library. The configuration format is compatible with the radiusclient-ng and freeradius-client formats.</p>
<p>Note: To preserve compatibility with libraries of the same API which don't load the dictionary care is taken not to reload the same filename twice even if instructed to.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>filename</b></dt> 
<dd>a name of a file.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>new rc_handle on success, NULL when failure.</p> <h2>SEE ALSO</h2>
<p><i>radcli.h</i>(3), <i>rc_aaa</i>(3), <i>rc_aaa_ctx</i>(3), <i>rc_aaa_ctx_free</i>(3), <i>rc_aaa_ctx_get_secret</i>(3), <i>rc_aaa_ctx_get_vector</i>(3), <i>rc_aaa_ctx_server</i>(3), <i>rc_acct</i>(3), <i>rc_acct_proxy</i>(3), <i>rc_add_config</i>(3), <i>rc_apply_config</i>(3), <i>rc_auth</i>(3), <i>rc_auth_proxy</i>(3), <i>rc_avpair_add</i>(3), <i>rc_avpair_assign</i>(3), <i>rc_avpair_copy</i>(3), <i>rc_avpair_free</i>(3), <i>rc_avpair_gen</i>(3), <i>rc_avpair_get</i>(3), <i>rc_avpair_get_attr</i>(3), <i>rc_avpair_get_in6</i>(3), <i>rc_avpair_get_raw</i>(3), <i>rc_avpair_get_uint32</i>(3), <i>rc_avpair_insert</i>(3), <i>rc_avpair_log</i>(3), <i>rc_avpair_new</i>(3), <i>rc_avpair_next</i>(3), <i>rc_avpair_parse</i>(3), <i>rc_avpair_remove</i>(3), <i>rc_avpair_tostr</i>(3), <i>rc_buildreq</i>(3), <i>rc_check</i>(3), <i>rc_check_tls</i>(3), <i>rc_conf_int</i>(3), <i>rc_conf_srv</i>(3), <i>rc_conf_str</i>(3), <i>rc_config_free</i>(3), <i>rc_config_init</i>(3), <i>rc_destroy</i>(3), <i>rc_dict_findattr</i>(3), <i>rc_dict_findval</i>(3), <i>rc_dict_findvend</i>(3), <i>rc_dict_free</i>(3), <i>rc_dict_getattr</i>(3), <i>rc_dict_getval</i>(3), <i>rc_dict_getvend</i>(3), <i>rc_find_server_addr</i>(3), <i>rc_get_socket_type</i>(3), <i>rc_get_srcaddr</i>(3), <i>rc_getport</i>(3), <i>rc_mksid</i>(3), <i>rc_new</i>(3), <i>rc_openlog</i>(3), <i>rc_own_hostname</i>(3), <i>rc_read_config</i>(3), <i>rc_read_dictionary</i>(3), <i>rc_read_dictionary_from_buffer</i>(3), <i>rc_send_server</i>(3), <i>rc_setdebug</i>(3), <i>rc_test_config</i>(3), <i>rc_tls_fd</i>(3)</p>
