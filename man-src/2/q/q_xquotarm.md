---
title: "Q_XQUOTARM(2)"
name: "q_xquotarm"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xquotarm/"
description: "q_xquotarm – free disk space taken by disk quotas"
---

<p>Q_XQUOTARM – free disk space taken by disk quotas</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_XQUOTARM, type), const char *_Nullable special, 0,
             caddr_t addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XQUOTARM, type), 0,
            unsigned int *addr);</code></pre><h2>DESCRIPTION</h2>
<p>Free the disk space taken by disk quotas.</p>
<p>The <i>addr</i> argument should be a pointer to an <i>unsigned int</i> value containing flags (the same as in <i>.d_flags</i> field of the <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type) structure) which identify what types of quota should be removed.</p>
<p>Quotas must have already been turned off.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p>
<dl> 
<dt><b>EINVAL</b> (since Linux 5.5)</dt> 
<dd><i>addr</i> does not point to valid quota types.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Buggy until Linux 3.16.</p> <h2>CAVEATS</h2>
<p>The quota <i>type</i> argument is ignored, but should remain valid in order to pass preliminary quotactl syscall handler checks.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-fs_disk_quota/">fs_disk_quota</a></b>(2type)</p>
