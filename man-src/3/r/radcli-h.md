---
title: "radcli.h(3)"
name: "radcli-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-radcli-h/"
description: "radcli.h –"
---

<p>radcli.h –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;radcli/radcli.h&gt;</code></pre><h2>DESCRIPTION</h2> <pre><b></b>
<b>int            rc_aaa(rc_handle *, uint32_t, VALUE_PAIR *, VALUE_PAIR **, char *, int, rc_standard_codes);</b>
<b>int            rc_aaa_ctx(rc_handle *, RC_AAA_CTX **, uint32_t, VALUE_PAIR *, VALUE_PAIR **, char *, int, rc_standard_codes);</b>
<b>void           rc_aaa_ctx_free(RC_AAA_CTX *);</b>
<b>const char    *rc_aaa_ctx_get_secret(RC_AAA_CTX *);</b>
<b>const void    *rc_aaa_ctx_get_vector(RC_AAA_CTX *);</b>
<b>int            rc_aaa_ctx_server(rc_handle *, RC_AAA_CTX **, SERVER *, rc_type, uint32_t, VALUE_PAIR *, VALUE_PAIR **, char *, int, rc_standard_codes);</b>
<b>int            rc_acct(rc_handle *, uint32_t, VALUE_PAIR *);</b>
<b>int            rc_acct_proxy(rc_handle *, VALUE_PAIR *);</b>
<b>int            rc_add_config(rc_handle *, char const *, char const *, char const *, int);</b>
<b>int            rc_apply_config(rc_handle *);</b>
<b>int            rc_auth(rc_handle *, uint32_t, VALUE_PAIR *, VALUE_PAIR **, char *);</b>
<b>int            rc_auth_proxy(rc_handle *, VALUE_PAIR *, VALUE_PAIR **, char *);</b>
<b>VALUE_PAIR    *rc_avpair_add(rc_handle const *, VALUE_PAIR **, int, void const *, int, int);</b>
<b>int            rc_avpair_assign(VALUE_PAIR *, void const *, int);</b>
<b>VALUE_PAIR    *rc_avpair_copy(VALUE_PAIR *);</b>
<b>void           rc_avpair_free(VALUE_PAIR *);</b>
<b>VALUE_PAIR    *rc_avpair_gen(rc_handle const *, VALUE_PAIR *, unsigned char const *, int, int);</b>
<b>VALUE_PAIR    *rc_avpair_get(VALUE_PAIR *, int, int);</b>
<b>void           rc_avpair_get_attr(VALUE_PAIR *, unsigned *, unsigned *);</b>
<b>int            rc_avpair_get_in6(VALUE_PAIR *, struct in6_addr *, unsigned *);</b>
<b>int            rc_avpair_get_raw(VALUE_PAIR *, char **, unsigned *);</b>
<b>int            rc_avpair_get_uint32(VALUE_PAIR *, uint32_t *);</b>
<b>void           rc_avpair_insert(VALUE_PAIR **, VALUE_PAIR *, VALUE_PAIR *);</b>
<b>char          *rc_avpair_log(rc_handle const *, VALUE_PAIR *, char *, size_t);</b>
<b>VALUE_PAIR    *rc_avpair_new(rc_handle const *, int, void const *, int, int);</b>
<b>VALUE_PAIR    *rc_avpair_next(VALUE_PAIR *);</b>
<b>int            rc_avpair_parse(rc_handle const *, char const *, VALUE_PAIR **);</b>
<b>void           rc_avpair_remove(VALUE_PAIR **, int, int);</b>
<b>int            rc_avpair_tostr(rc_handle const *, VALUE_PAIR *, char *, int, char *, int);</b>
<b>void           rc_buildreq(rc_handle const *, SEND_DATA *, int, char *, unsigned short, char *, int, int);</b>
<b>int            rc_check(rc_handle *, char *, char *, unsigned short, char *);</b>
<b>int            rc_check_tls(rc_handle *);</b>
<b>int            rc_conf_int(rc_handle const *, char const *);</b>
<b>SERVER        *rc_conf_srv(rc_handle const *, char const *);</b>
<b>char          *rc_conf_str(rc_handle const *, char const *);</b>
<b>void           rc_config_free(rc_handle *);</b>
<b>rc_handle     *rc_config_init(rc_handle *);</b>
<b>void           rc_destroy(rc_handle *);</b>
<b>DICT_ATTR     *rc_dict_findattr(rc_handle const *, char const *);</b>
<b>DICT_VALUE    *rc_dict_findval(rc_handle const *, char const *);</b>
<b>DICT_VENDOR   *rc_dict_findvend(rc_handle const *, char const *);</b>
<b>void           rc_dict_free(rc_handle *);</b>
<b>DICT_ATTR     *rc_dict_getattr(rc_handle const *, int);</b>
<b>DICT_VALUE    *rc_dict_getval(rc_handle const *, uint32_t, char const *);</b>
<b>DICT_VENDOR   *rc_dict_getvend(rc_handle const *, int);</b>
<b>int            rc_find_server_addr(rc_handle const *, char const *, struct addrinfo **, char *, rc_type);</b>
<b>rc_socket_type rc_get_socket_type(rc_handle *);</b>
<b>int            rc_get_srcaddr(struct sockaddr *, const struct sockaddr *);</b>
<b>unsigned short rc_getport(int);</b>
<b>char          *rc_mksid(void);</b>
<b>rc_handle     *rc_new(void);</b>
<b>void           rc_openlog(char const *);</b>
<b>int            rc_own_hostname(char *, int);</b>
<b>rc_handle     *rc_read_config(char const *);</b>
<b>int            rc_read_dictionary(rc_handle *, char const *);</b>
<b>int            rc_read_dictionary_from_buffer(rc_handle *, char const *, size_t);</b>
<b>int            rc_send_server(rc_handle *, SEND_DATA *, char *, rc_type);</b>
<b>void           rc_setdebug(int);</b>
<b>int            rc_test_config(rc_handle *, char const *);</b>
<b>int            rc_tls_fd(rc_handle *);</b>
<b></b></pre> <h3></h3>
<p>this structure directly. Use the rc_avpair_get_ functions.</p>
 <pre><b></b>
<b>struct rc_value_pair {</b>
<b>  char                   </b><i>name</i><b>;      // attribute name if known. </b>
<b>  unsigned               </b><i>attribute</i><b>; // attribute numeric value of type rc_attr_id. </b>
<b>  rc_attr_type           </b><i>type</i><b>;      // attribute type. </b>
<b>  uint32_t               </b><i>lvalue</i><b>;    // attribute value if type is PW_TYPE_INTEGER, PW_TYPE_DATE or PW_TYPE_IPADDR. </b>
<b>  char                   </b><i>strvalue</i><b>;  // contains attribute value in other cases. </b>
<b>  struct rc_value_pair  *</b><i>next</i><b>;</b>
<b>  char                   </b><i>pad</i><b>;       // unused pad </b>
<b>};</b>
<b></b><i></i></pre> <h3></h3>
 <pre><b></b>
<b>struct send_data {</b>
<b>  uint8_t      </b><i>code</i><b>;          // RADIUS packet code. </b>
<b>  uint8_t      </b><i>seq_nbr</i><b>;       // Packet sequence number. </b>
<b>  char        *</b><i>server</i><b>;        // Name/addrress of RADIUS server. </b>
<b>  int          </b><i>svc_port</i><b>;      // RADIUS protocol destination port. </b>
<b>  char        *</b><i>secret</i><b>;        // Shared secret of RADIUS server. </b>
<b>  int          </b><i>timeout</i><b>;       // Session timeout in seconds. </b>
<b>  int          </b><i>retries</i><b>;</b>
<b>  VALUE_PAIR  *</b><i>send_pairs</i><b>;    // More a/v pairs to send. </b>
<b>  VALUE_PAIR  *</b><i>receive_pairs</i><b>; // Where to place received a/v pairs. </b>
<b>};</b>
<b></b><i></i></pre> <h3></h3>
<p>this structure directly, it is included for backwards compatibility only. Several of its fields have been deprecated.</p>
 <pre><b></b>
<b>struct server {</b>
<b>  int      </b><i>max</i><b>;</b>
<b>  char    *</b><i>name</i><b>;</b>
<b>  uint16_t </b><i>port</i><b>;</b>
<b>  char    *</b><i>secret</i><b>;</b>
<b>  double   </b><i>deadtime_ends</i><b>; // unused </b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>rc_aaa</i>(3), <i>rc_aaa_ctx</i>(3), <i>rc_aaa_ctx_free</i>(3), <i>rc_aaa_ctx_get_secret</i>(3), <i>rc_aaa_ctx_get_vector</i>(3), <i>rc_aaa_ctx_server</i>(3), <i>rc_acct</i>(3), <i>rc_acct_proxy</i>(3), <i>rc_add_config</i>(3), <i>rc_apply_config</i>(3), <i>rc_auth</i>(3), <i>rc_auth_proxy</i>(3), <i>rc_avpair_add</i>(3), <i>rc_avpair_assign</i>(3), <i>rc_avpair_copy</i>(3), <i>rc_avpair_free</i>(3), <i>rc_avpair_gen</i>(3), <i>rc_avpair_get</i>(3), <i>rc_avpair_get_attr</i>(3), <i>rc_avpair_get_in6</i>(3), <i>rc_avpair_get_raw</i>(3), <i>rc_avpair_get_uint32</i>(3), <i>rc_avpair_insert</i>(3), <i>rc_avpair_log</i>(3), <i>rc_avpair_new</i>(3), <i>rc_avpair_next</i>(3), <i>rc_avpair_parse</i>(3), <i>rc_avpair_remove</i>(3), <i>rc_avpair_tostr</i>(3), <i>rc_buildreq</i>(3), <i>rc_check</i>(3), <i>rc_check_tls</i>(3), <i>rc_conf_int</i>(3), <i>rc_conf_srv</i>(3), <i>rc_conf_str</i>(3), <i>rc_config_free</i>(3), <i>rc_config_init</i>(3), <i>rc_destroy</i>(3), <i>rc_dict_findattr</i>(3), <i>rc_dict_findval</i>(3), <i>rc_dict_findvend</i>(3), <i>rc_dict_free</i>(3), <i>rc_dict_getattr</i>(3), <i>rc_dict_getval</i>(3), <i>rc_dict_getvend</i>(3), <i>rc_find_server_addr</i>(3), <i>rc_get_socket_type</i>(3), <i>rc_get_srcaddr</i>(3), <i>rc_getport</i>(3), <i>rc_mksid</i>(3), <i>rc_new</i>(3), <i>rc_openlog</i>(3), <i>rc_own_hostname</i>(3), <i>rc_read_config</i>(3), <i>rc_read_dictionary</i>(3), <i>rc_read_dictionary_from_buffer</i>(3), <i>rc_send_server</i>(3), <i>rc_setdebug</i>(3), <i>rc_test_config</i>(3), <i>rc_tls_fd</i>(3)</p>
