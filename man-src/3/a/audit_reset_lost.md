---
title: "audit_reset_lost(3)"
name: "audit_reset_lost"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_reset_lost/"
description: "audit_reset_lost – reset lost event counter"
---

<p>audit_reset_lost – reset lost event counter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_reset_lost(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_reset_lost</b>() resets the kernel's lost event counter using the descriptor <i>fd</i> which must be an open audit netlink socket. This call requires that the kernel support <b>AUDIT_FEATURE_BITMAP_LOST_RESET</b>.</p> <h2>RETURN VALUE</h2>
<p>The return value is &lt;= 0 on error, otherwise it is the netlink sequence id number.</p> <h2>SEE ALSO</h2>
<p><b>audit_get_features</b>(3), <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3), <b><a href="/docs/linux/man/8-auditctl/">auditctl</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
