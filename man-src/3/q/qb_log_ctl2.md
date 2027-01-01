---
title: "qb_log_ctl2(3)"
name: "qb_log_ctl2"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_ctl2/"
description: "qb_log_ctl2 – Extension of main logging control function accepting also strings."
---

<p>qb_log_ctl2 – Extension of main logging control function accepting also strings.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
int32_t qb_log_ctl2(
    /*
     * QB_LOG_SYSLOG, QB_LOG_STDERR or result from qb_log_file_open()
     */
    int32_t            target,
    /*
     * configuration directive ("what to configure") that accepts either
     * int32_t or a null-terminated string argument determining the new value unless
     * ignored for particular directive (compatible directives: those valid for
     * qb_log_ctlQB_LOG_CONF_IDENT) 
     */
    enum qb_log_conf   conf_type,
    /*
     * the new value for a state-changing configuration directive, ignored
     * otherwise; for QB_LOG_CONF_IDENT, 's' member as new identifier to openlog(), for
     * all qb_log_ctl-compatible ones, 'i32' member is assumed (although a
     * preferred way is to use that original function directly as it allows for more type
     * safety)
     */
    qb_log_ctl2_arg_t  arg
);</code></pre><h2>PARAMS</h2>
<p><b>target </b><i>QB_LOG_SYSLOG, QB_LOG_STDERR or result from </i><i>qb_log_file_open()</i><i></i></p>
<p><b>conf_type </b><i>configuration directive (&quot;what to configure&quot;) that accepts either </i><b>int32_t</b><i> or a null-terminated string argument determining the new value unless ignored for particular directive (compatible directives: those valid for qb_log_ctlQB_LOG_CONF_IDENT)</i> <i></i><b></b></p>
<p><b>arg </b><i>the new value for a state-changing configuration directive, ignored otherwise; for QB_LOG_CONF_IDENT, 's' member as new identifier to openlog(), for all qb_log_ctl-compatible ones, 'i32' member is assumed (although a preferred way is to use that original function directly as it allows for more type safety) </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_log_ctl2_arg_t {</b>
<b></b>
<b></b>
<b>    </b><b>int32_t       </b><b></b><i>i32</i><b>;</b>
<b></b><b></b>
<b>    </b><b>const char   *</b><b></b><i>s</i><b>;</b>
<b>};</b>
<b></b><i></i></pre>

<pre><b></b>
<b>enum qb_log_conf {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_ENABLED</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_FACILITY</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_DEBUG</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_SIZE</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_THREADED</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_PRIORITY_BUMP</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_STATE_GET</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_FILE_SYNC</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_EXTENDED</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_IDENT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_MAX_LINE_LEN</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_ELLIPSIS</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_CONF_USE_JOURNAL</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>NOTE</h2>
<p>You can use <i>QB_LOG_CTL2_I32</i> and <i>QB_LOG_CTL2_S</i> macros for a convenient on-the-fly construction of the object to be passed as an <b>arg</b> argument.</p> <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
