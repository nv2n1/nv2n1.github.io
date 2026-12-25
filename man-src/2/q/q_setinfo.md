---
title: "Q_SETINFO(2)"
name: "q_setinfo"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_setinfo/"
description: "q_setinfo – set information about quotafile"
---

<p>Q_SETINFO – set information about quotafile</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_SETINFO, type), const char *_Nullable special, 0,
             caddr_t addr);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_SETINFO, type), 0,
            struct dqinfo *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Set information about quotafile.</p>
<p>The <i>addr</i> argument should be a pointer to a <b><a href="/docs/linux/man/2-dqinfo/">dqinfo</a></b>(2type) structure. The <i>.dqi_valid</i> field of the <b><a href="/docs/linux/man/2-dqinfo/">dqinfo</a></b>(2type) structure indicates the entries in the structure that have been set by the caller.</p>
<p>This operation requires privilege (<b>CAP_SYS_ADMIN</b>).</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.22.</p>
<p>This operation supersedes the <b>Q_SETGRACE</b> and <b>Q_SETFLAGS</b> operations in the previous quota interfaces.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_getinfo/">Q_GETINFO</a></b>(2const) <b><a href="/docs/linux/man/2-dqinfo/">dqinfo</a></b>(2type)</p>
