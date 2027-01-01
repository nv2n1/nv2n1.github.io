---
title: "qb_log_ctl(3)"
name: "qb_log_ctl"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_ctl/"
description: "qb_log_ctl – Main logging control function."
---

<p>qb_log_ctl – Main logging control function.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
int32_t qb_log_ctl(
    /*
     * QB_LOG_SYSLOG, QB_LOG_STDERR or result from qb_log_file_open()
     */
    int32_t           target,
    /*
     * configuration directive ("what to configure") that accepts int32_t
     * argument determining the new value unless ignored for particular directive
     * altogether (incompatible directives: QB_LOG_CONF_IDENT)
     */
    enum qb_log_conf  conf_type,
    /*
     * the new value for a state-changing configuration directive, ignored
     * otherwise
     */
    int32_t           arg
);</code></pre><h2>PARAMS</h2>
<p><b>target </b><i>QB_LOG_SYSLOG, QB_LOG_STDERR or result from </i><i>qb_log_file_open()</i><i></i></p>
<p><b>conf_type </b><i>configuration directive (&quot;what to configure&quot;) that accepts </i><b>int32_t</b><i> argument determining the new value unless ignored for particular directive altogether (incompatible directives: QB_LOG_CONF_IDENT) </i><b></b></p>
<p><b>arg </b><i>the new value for a state-changing configuration directive, ignored otherwise </i></p>  <h2>STRUCTURES</h2>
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
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p><b>-errno </b>on error</p>
<p><b>0 </b>on success</p>
<p><b>qb_log_target_state </b>for QB_LOG_CONF_STATE_GET</p> <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
