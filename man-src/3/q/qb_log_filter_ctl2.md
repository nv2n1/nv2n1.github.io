---
title: "qb_log_filter_ctl2(3)"
name: "qb_log_filter_ctl2"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_filter_ctl2/"
description: "qb_log_filter_ctl2 – This extends qb_log_filter_ctl() by been able to provide a high_priority."
---

<p>qb_log_filter_ctl2 – This extends <i>qb_log_filter_ctl()</i> by been able to provide a high_priority.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
int32_t qb_log_filter_ctl2(
    int32_t                  value,
    enum qb_log_filter_conf  c,
    enum qb_log_filter_type  type,
    const char              *text,
    uint8_t                  high_priority,
    uint8_t                  low_priority
);</code></pre> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum qb_log_filter_conf {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_ADD</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_REMOVE</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_CLEAR_ALL</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_TAG_SET</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_TAG_CLEAR</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_TAG_CLEAR_ALL</i><b>;</b>
<b>};</b>
<b></b><i></i></pre>

<pre><b></b>
<b>enum qb_log_filter_type {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_FILE</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_FUNCTION</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_FORMAT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_FILE_REGEX</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_FUNCTION_REGEX</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOG_FILTER_FORMAT_REGEX</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
