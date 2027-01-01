---
title: "qb_log_init(3)"
name: "qb_log_init"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_init/"
description: "qb_log_init – Init the logging system."
---

<p>qb_log_init – Init the logging system.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
void qb_log_init(
    const char   *name,      /* will be passed into openlog() */
    int32_t       facility,  /* default for all new targets. */
    uint8_t       priority   /* a basic filter with this priority will be added. */
);</code></pre><h2>PARAMS</h2>
<p><b>name </b><i>will be passed into openlog() </i></p>
<p><b>facility </b><i>default for all new targets. </i></p>
<p><b>priority </b><i>a basic filter with this priority will be added. </i></p>  <h2>SEE ALSO</h2>
<p><i>qb_log_filter_fn_set</i>(3), <i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
