---
title: "Q_GETFMT(2)"
name: "q_getfmt"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_getfmt/"
description: "q_getfmt – get quota format"
---

<p>Q_GETFMT – get quota format</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_GETFMT, type), const char *_Nullable special, int id,
             caddr_t addr);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETFMT, type), int id,
            int32_t *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Get quota format used on the specified filesystem.</p>
<p>The <i>addr</i> argument should be a pointer to a 4-byte buffer where the format number will be stored.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.22.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_quotaon/">Q_QUOTAON</a></b>(2const)</p>
