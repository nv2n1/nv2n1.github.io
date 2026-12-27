---
title: "audit_reset_backlog_wait_time_actual(3)"
name: "audit_reset_backlog_wait_time_actual"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_reset_backlog_wait_time_actual/"
description: "audit_reset_backlog_wait_time_actual – reset backlog wait time actual counter"
---

<p>audit_reset_backlog_wait_time_actual – reset backlog wait time actual counter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_reset_backlog_wait_time_actual(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_reset_backlog_wait_time_actual</b>() resets the kernel's running total of how long system calls have waited for space in the audit event queue. The <i>fd</i> must be an open audit netlink socket. This call is useful when administrators enable backlog waiting via the <b><a href="/docs/linux/man/3-audit_set_backlog_wait_time/">audit_set_backlog_wait_time</a></b>(3) option to preserve events in tight memory situations. Periodically clearing the counter allows detection of renewed backlog waiting after changing the queue size or wait time. The kernel must support the <b>AUDIT_STATUS_BACKLOG_WAIT_TIME_ACTUAL</b> field for this call to succeed.</p> <h2>RETURN VALUE</h2>
<p>The return value is &lt;= 0 on error, otherwise it is the netlink sequence id number.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_set_backlog_wait_time/">audit_set_backlog_wait_time</a></b>(3), <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3), <b><a href="/docs/linux/man/8-auditctl/">auditctl</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
