---
title: "Q_XQUOTASYNC(2)"
name: "q_xquotasync"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xquotasync/"
description: "q_xquotasync – no-op"
---

<p>Q_XQUOTASYNC – no-op</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
[[deprecated]]
int quotactl(QCMD(Q_XQUOTASYNC, type), NULL, 0, NULL);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[deprecated]]
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XQUOTASYNC, type));</code></pre><h2>DESCRIPTION</h2>
<p>This operation was an XFS quota equivalent to <b><a href="/docs/linux/man/2-q_sync/">Q_SYNC</a></b>(2const), but it is no-op since Linux 3.4, as <b><a href="/docs/linux/man/1-sync/">sync</a></b>(1) writes quota information to disk now (in addition to the other filesystem metadata that it writes out).</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2)</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2)</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.15. No-op since Linux 3.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2)</p>
