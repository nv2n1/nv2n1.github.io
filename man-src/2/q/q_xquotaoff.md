---
title: "Q_XQUOTAOFF(2)"
name: "q_xquotaoff"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xquotaoff/"
description: "q_xquotaoff – turn off quotas for an XFS filesystem"
---

<p>Q_XQUOTAOFF – turn off quotas for an XFS filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_XQUOTAOFF, type), const char *_Nullable special, 0,
             caddr_t addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XQUOTAOFF, type), 0,
            unsigned int *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Turn off quotas for an XFS filesystem.</p>
<p>As with <b><a href="/docs/linux/man/2-q_xquotaon/">Q_XQUOTAON</a></b>(2const), XFS filesystems expect a pointer to an <i>unsigned int</i> that specifies whether quota accounting and/or limit enforcement need to be turned off (using the same flags as for <b><a href="/docs/linux/man/2-q_xquotaon/">Q_XQUOTAON</a></b>(2const)).</p>
<p>This operation requires privilege (<b>CAP_SYS_ADMIN</b>).</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_xquotaon/">Q_XQUOTAON</a></b>(2const)</p>
