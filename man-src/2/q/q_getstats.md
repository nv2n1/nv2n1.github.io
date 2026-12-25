---
title: "Q_GETSTATS(2)"
name: "q_getstats"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_getstats/"
description: "q_getstats – get statistics about the quota subsystem"
---

<p>Q_GETSTATS – get statistics about the quota subsystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
[[deprecated]]
int quotactl(QCMD(Q_GETSTATS, type), NULL, 0,
             caddr_t addr);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[deprecated]]
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETSTATS, type), 0,
            struct dqstats *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Get statistics and other generic information about the quota subsystem.</p>
<p>The <i>addr</i> argument should be a pointer to a <i>dqstats</i> structure in which data should be stored. This structure is defined in <i>&lt;sys/quota.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>This operation is obsolete and was removed in Linux 2.4.22.</p>
<p>Files in <i>/proc/sys/fs/quota/</i> carry the information instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2)</p>
