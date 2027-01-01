---
title: "qb_log_format_set(3)"
name: "qb_log_format_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_format_set/"
description: "qb_log_format_set – Set the format specifiers."
---

<p>qb_log_format_set – Set the format specifiers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
void qb_log_format_set(
    int32_t       t,
    const char   *format
);</code></pre><h2>DESCRIPTION</h2>
<p>%n FUNCTION NAME</p>
<p>%f FILENAME</p>
<p>%l FILELINE</p>
<p>%p PRIORITY</p>
<p>%t TIMESTAMP</p>
<p>%T TIMESTAMP with milliseconds</p>
<p>%b BUFFER</p>
<p>%g TAGS</p>
<p>%N name (passed into qb_log_init)</p>
<p>%P PID</p>
<p>%H hostname</p>
<p>Any number between % and character specify field length to pad or chop.</p> <h2>NOTE</h2>
<p>Some of the fields are immediately evaluated and remembered for performance reasons, so whenlog messages carry PIDs (not the default) this function needs to be reinvoked following <b>fork</b> (<b>clone</b>) in the respective children. When already linking with <b>libpthread</b>, <b>pthread_atfork</b> callback registration could be useful.</p> <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
