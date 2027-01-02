---
title: "rc_avpair_insert(3)"
name: "rc_avpair_insert"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rc_avpair_insert/"
description: "rc_avpair_insert –"
---

<p>rc_avpair_insert –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;radcli/radcli.h&gt;
void rc_avpair_insert(
    VALUE_PAIR  **a,
    VALUE_PAIR   *p,
    VALUE_PAIR   *b
);</code></pre><h2>DESCRIPTION</h2>
<p>Insert a VALUE_PAIR into a list</p>
<p>Given the address of an existing list &quot;a&quot; and a pointer to an entry &quot;p&quot; in that list, add the value pair &quot;b&quot; to the &quot;a&quot; list after the &quot;p&quot; entry. If &quot;p&quot; is NULL, add the value pair &quot;b&quot; to the end of &quot;a&quot;.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>a</b></dt> 
<dd>a VALUE_PAIR array of values.  </dd> 
<dt><b>p</b></dt> 
<dd>a pointer to a VALUE_PAIR in a.  </dd> 
<dt><b>b</b></dt> 
<dd>The VALUE_PAIR pointer to add in a.  </dd>
</dl> <h2>STRUCTURES</h2> <h3></h3>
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
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>radcli.h</i>(3), <i>rc_aaa</i>(3), <i>rc_aaa_ctx</i>(3), <i>rc_aaa_ctx_free</i>(3), <i>rc_aaa_ctx_get_secret</i>(3), <i>rc_aaa_ctx_get_vector</i>(3), <i>rc_aaa_ctx_server</i>(3), <i>rc_acct</i>(3), <i>rc_acct_proxy</i>(3), <i>rc_add_config</i>(3), <i>rc_apply_config</i>(3), <i>rc_auth</i>(3), <i>rc_auth_proxy</i>(3), <i>rc_avpair_add</i>(3), <i>rc_avpair_assign</i>(3), <i>rc_avpair_copy</i>(3), <i>rc_avpair_free</i>(3), <i>rc_avpair_gen</i>(3), <i>rc_avpair_get</i>(3), <i>rc_avpair_get_attr</i>(3), <i>rc_avpair_get_in6</i>(3), <i>rc_avpair_get_raw</i>(3), <i>rc_avpair_get_uint32</i>(3), <i>rc_avpair_insert</i>(3), <i>rc_avpair_log</i>(3), <i>rc_avpair_new</i>(3), <i>rc_avpair_next</i>(3), <i>rc_avpair_parse</i>(3), <i>rc_avpair_remove</i>(3), <i>rc_avpair_tostr</i>(3), <i>rc_buildreq</i>(3), <i>rc_check</i>(3), <i>rc_check_tls</i>(3), <i>rc_conf_int</i>(3), <i>rc_conf_srv</i>(3), <i>rc_conf_str</i>(3), <i>rc_config_free</i>(3), <i>rc_config_init</i>(3), <i>rc_destroy</i>(3), <i>rc_dict_findattr</i>(3), <i>rc_dict_findval</i>(3), <i>rc_dict_findvend</i>(3), <i>rc_dict_free</i>(3), <i>rc_dict_getattr</i>(3), <i>rc_dict_getval</i>(3), <i>rc_dict_getvend</i>(3), <i>rc_find_server_addr</i>(3), <i>rc_get_socket_type</i>(3), <i>rc_get_srcaddr</i>(3), <i>rc_getport</i>(3), <i>rc_mksid</i>(3), <i>rc_new</i>(3), <i>rc_openlog</i>(3), <i>rc_own_hostname</i>(3), <i>rc_read_config</i>(3), <i>rc_read_dictionary</i>(3), <i>rc_read_dictionary_from_buffer</i>(3), <i>rc_send_server</i>(3), <i>rc_setdebug</i>(3), <i>rc_test_config</i>(3), <i>rc_tls_fd</i>(3)</p>
