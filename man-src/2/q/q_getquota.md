---
title: "Q_GETQUOTA(2)"
name: "q_getquota"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_getquota/"
description: "q_getquota – get disk quota limits and current usage for user or group"
---

<p>Q_GETQUOTA – get disk quota limits and current usage for user or group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_GETQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETQUOTA, type),
            int id, struct dqblk *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Get disk quota limits and current usage for user or group <i>id</i>.</p>
<p>The <i>addr</i> argument is a pointer to a <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type) structure.</p>
<p>Currently, the kernel fills in all entries of the <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type) structure and marks them as valid in the <i>.dqb_valid</i> field.</p>
<p>Unprivileged users may retrieve only their own quotas; a privileged user (<b>CAP_SYS_ADMIN</b>) can retrieve the quotas of any user.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_getnextquota/">Q_GETNEXTQUOTA</a></b>(2const), <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type)</p>
