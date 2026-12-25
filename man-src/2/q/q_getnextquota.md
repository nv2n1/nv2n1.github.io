---
title: "Q_GETNEXTQUOTA(2)"
name: "q_getnextquota"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_getnextquota/"
description: "q_getnextquota – get disk quota limits and current usage for next user or group"
---

<p>Q_GETNEXTQUOTA – get disk quota limits and current usage for next user or group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_GETNEXTQUOTA, type), const char *_Nullable special,
             int id, caddr_t addr);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_GETNEXTQUOTA, type),
            int id, struct nextdqblk *addr);
#include &lt;sys/quota.h&gt;
struct nextdqblk {
	uint64_t  dqb_bhardlimit;
	uint64_t  dqb_bsoftlimit;
	uint64_t  dqb_curspace;
	uint64_t  dqb_ihardlimit;
	uint64_t  dqb_isoftlimit;
	uint64_t  dqb_curinodes;
	uint64_t  dqb_btime;
	uint64_t  dqb_itime;
	uint32_t  dqb_valid;
	uint32_t  dqb_id;
};</code></pre><h2>DESCRIPTION</h2>
<p>This operation is the same as <b><a href="/docs/linux/man/2-q_getquota/">Q_GETQUOTA</a></b>(2const), but it returns quota information for the next ID greater than or equal to <i>id</i> that has a quota set.</p>
<p>The <i>addr</i> argument is a pointer to a <i>nextdqblk</i> structure whose fields are as for the <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type), except for the addition of a <i>.dqb_id</i> field that is used to return the ID for which quota information is being returned.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p>
<dl> 
<dt><b>ESRCH</b></dt> 
<dd>There is no ID greater than or equal to <i>id</i> that has an active quota.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.6.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_getquota/">Q_GETQUOTA</a></b>(2const), <b><a href="/docs/linux/man/2-dqblk/">dqblk</a></b>(2type)</p>
