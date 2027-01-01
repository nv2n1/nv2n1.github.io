---
title: "qb_log_from_external_source(3)"
name: "qb_log_from_external_source"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_from_external_source/"
description: "qb_log_from_external_source – This function is to import logs from other code (like libraries) that provide a callback with their logs."
---

<p>qb_log_from_external_source – This function is to import logs from other code (like libraries) that provide a callback with their logs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
void qb_log_from_external_source(
    const char   *function,  /* originating function name */
    const char   *filename,  /* originating filename */
    const char   *format,    /* format string */
    uint8_t       priority,  /* this takes syslog priorities. */
    uint32_t      lineno,    /* file line number */
    /*
     * this is a uint32_t that you can use with
     * qb_log_tags_stringify_fn_set() to "tag" a log message with a feature or sub-system then you can use
     * "%g" in the format specifer to print it out.
     */
    uint32_t      tags,
    ...           
);</code></pre><h2>PARAMS</h2>
<p><b>function </b><i>originating function name </i></p>
<p><b>filename </b><i>originating filename </i></p>
<p><b>format </b><i>format string </i></p>
<p><b>priority </b><i>this takes syslog priorities. </i></p>
<p><b>lineno </b><i>file line number </i></p>
<p><b>tags </b><i>this is a uint32_t that you can use with </i><i>qb_log_tags_stringify_fn_set()</i> to &quot;tag&quot; a log message with a feature or sub-system then you can use &quot;%g&quot; in the format specifer to print it out. <i></i></p>
<p><b> </b><i>(null)</i></p>  <h2>NOTE</h2>
<p>the performance of this will not impress you, as the filtering is done on each log message, not beforehand. So try doing basic pre-filtering.</p> <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
