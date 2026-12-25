---
title: "Q_XGETNEXTQUOTA(2)"
name: "q_xgetnextquota"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xgetnextquota/"
description: "q_xgetnextquota – get disk quota limits for next user or group for an XFS filesystem"
---

<p>Q_XGETNEXTQUOTA – get disk quota limits for next user or group for an XFS filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_XGETNEXTQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETNEXTQUOTA, type),
             int id, struct fs_disk_quota *addr);</code></pre><h2>DESCRIPTION</h2>
<p>This operation is the same as <b><a href="/docs/linux/man/2-q_xgetquota/">Q_XGETQUOTA</a></b>(2const), but it returns (in the <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type) structure pointed to by <i>addr</i>) quota information for the next ID greater than or equal to <i>id</i> that has a quota set.</p>
<p>Since <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type) already has <i>q_id</i> field, no separate structure type is needed (in contrast with <b><a href="/docs/linux/man/2-q_getquota/">Q_GETQUOTA</a></b>(2const) and <b><a href="/docs/linux/man/2-q_getnextquota/">Q_GETNEXTQUOTA</a></b>(2const)).</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p>
<dl> 
<dt><b>ESRCH</b></dt> 
<dd>There is no ID greater than or equal to <i>id</i> that has an active quota.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.6.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_xgetquota/">Q_XGETQUOTA</a></b>(2const), <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type)</p>
