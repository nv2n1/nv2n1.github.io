---
title: "qb_log_callsites_register(3)"
name: "qb_log_callsites_register"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_callsites_register/"
description: "qb_log_callsites_register – If you are using dynamically loadable modules via dlopen() and you load them after qb_log_init() then after you load the module you will need to do the following to get the filters to work..."
---

<p>qb_log_callsites_register – If you are using dynamically loadable modules via dlopen() and you load them after <i>qb_log_init()</i> then after you load the module you will need to do the following to get the filters to work in that module:</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
int32_t qb_log_callsites_register(
    struct qb_log_callsite   *_start,
    struct qb_log_callsite   *_stop
);</code></pre><h2>DESCRIPTION</h2>
<pre>   _start = dlsym (dl_handle, QB_ATTR_SECTION_START_STR);
_stop = dlsym (dl_handle, QB_ATTR_SECTION_STOP_STR);
qb_log_callsites_register(_start, _stop);</pre>
 <h2>STRUCTURES</h2>
<pre>An instance of this structure is created for each log message with the message-id. 
<b></b>
<b>struct qb_log_callsite {</b>
<b></b>
<b></b>
<b>    </b><b>const char   *</b><b></b><i>function</i><b>;</b>
<b></b><b></b>
<b>    </b><b>const char   *</b><b></b><i>filename</i><b>;</b>
<b></b><b></b>
<b>    </b><b>const char   *</b><b></b><i>format</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint8_t       </b><b></b><i>priority</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint32_t      </b><b></b><i>lineno</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint32_t      </b><b></b><i>targets</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint32_t      </b><b></b><i>tags</i><b>;</b>
<b></b><b></b>
<b>    </b><b>const char   *</b><b></b><i>message_id</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
