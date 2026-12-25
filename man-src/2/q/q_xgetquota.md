---
title: "Q_XGETQUOTA(2)"
name: "q_xgetquota"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xgetquota/"
description: "q_xgetquota – get quota limits for an XFS filesystem"
---

<p>Q_XGETQUOTA – get quota limits for an XFS filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_XGETQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETQUOTA, type),
            int id, struct fs_disk_quota *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Get disk quota limits and current usage for user <i>id</i>.</p>
<p>The <i>addr</i> argument is a pointer to an <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type) structure.</p>
<p>Unprivileged users may retrieve only their own quotas; a privileged user (<b>CAP_SYS_ADMIN</b>) may retrieve the quotas of any user.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_xgetnextquota/">Q_XGETNEXTQUOTA</a></b>(2const), <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type)</p>
