---
title: "qb_log_filter_fn_set(3)"
name: "qb_log_filter_fn_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_log_filter_fn_set/"
description: "qb_log_filter_fn_set – Instead of using the qb_log_filter_ctl() functions you can apply the filters manually by defining a callback and setting the targets field using qb_bit_set() and qb_bit_clear() like the..."
---

<p>qb_log_filter_fn_set – Instead of using the <i>qb_log_filter_ctl()</i> functions you can apply the filters manually by defining a callback and setting the targets field using <i>qb_bit_set()</i> and <i>qb_bit_clear()</i> like the following below:</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qblog.h&gt;
int32_t qb_log_filter_fn_set(
    qb_log_filter_fn  fn
);</code></pre><h2>DESCRIPTION</h2>
<pre>static void
m_filter(struct qb_log_callsite *cs)
{
        if ((cs-&gt;priority &gt;= LOG_ALERT &amp;&amp;
             cs-&gt;priority &lt;= LOG_DEBUG) &amp;&amp;
             strcmp(cs-&gt;filename, &quot;my_c_file.c&quot;) == 0) {
                qb_bit_set(cs-&gt;targets, QB_LOG_SYSLOG);
        } else {
                qb_bit_clear(cs-&gt;targets, QB_LOG_SYSLOG);
        }
}</pre>
 <h2>SEE ALSO</h2>
<p><i>qb_log_from_external_source_va2</i>(3), <i>qb_log_thread_start</i>(3), <i>qb_log_target_user_data_get</i>(3), <i>qb_log_tags_stringify_fn_set</i>(3), <i>qb_log_file_reopen</i>(3), <i>qb_log_fini</i>(3), <i>qb_log_callsites_dump</i>(3), <i>qb_log_ctl2</i>(3), <i>qb_log_target_user_data_set</i>(3), <i>qb_log_target_format</i>(3), <i>qb_log_thread_priority_set</i>(3), <i>qb_log_facility2int</i>(3), <i>qb_log_callsites_register</i>(3), <i>qb_log_filter_ctl2</i>(3), <i>qb_log_file_close</i>(3), <i>qb_log_format_set</i>(3), <i>qb_log_real_</i>(3), <i>qb_log_from_external_source_va</i>(3), <i>qb_log_callsite_get</i>(3), <i>qb_log_blackbox_write_to_file</i>(3), <i>qb_log_real_va_</i>(3), <i>qb_log_from_external_source</i>(3), <i>qb_log_blackbox_print_from_file</i>(3), <i>qb_log_facility2str</i>(3), <i>qb_log_callsite_get2</i>(3), <i>qb_log_ctl</i>(3), <i>qb_log_filter_ctl</i>(3), <i>qb_log_custom_close</i>(3), <i>qb_log_init</i>(3), <i>qb_log_file_open</i>(3), <i>qb_log_custom_open</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Red Hat, Inc.</p>
