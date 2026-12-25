---
title: "Q_SETQUOTA(2)"
name: "q_setquota"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_setquota/"
description: "q_setquota – set quota information for user or group"
---

<p>Q_SETQUOTA – set quota information for user or group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_SETQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_SETQUOTA, type),
             int id, struct dqblk *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Set quota information for user or group <i>id</i>, using the information supplied in the <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type) structure pointed to by <i>addr</i>.</p>
<p>The <i>.dqb_valid</i> field of the <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type) structure indicates which entries in the structure have been set by the caller.</p>
<p>This operation requires privilege (<b>CAP_SYS_ADMIN</b>).</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The specified limits are out of the range allowed by the quota format.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p>
<p>This operation supersedes the <b>Q_SETQLIM</b> and <b>Q_SETUSE</b> operations in the previous quota interfaces.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type)</p>
