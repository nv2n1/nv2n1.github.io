---
title: "Q_SYNC(2)"
name: "q_sync"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_sync/"
description: "q_sync – synchronize on-disk copy of quota usages"
---

<p>Q_SYNC – synchronize on-disk copy of quota usages</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_SYNC, type), const char *_Nullable special, 0, NULL);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_SYNC, type));</code></pre><h2>DESCRIPTION</h2>
<p>Update the on-disk copy of quota usages for a filesystem.</p>
<p>For <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), if <i>special</i> is NULL, then all filesystems with active quotas are synchronized. <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2) always synchronizes only one filesystem.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2)</p>
