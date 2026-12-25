---
title: "Q_QUOTAON(2)"
name: "q_quotaon"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_quotaon/"
description: "q_quotaon – turn on quotas for a filesystem"
---

<p>Q_QUOTAON – turn on quotas for a filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_QUOTAON, type), const char *_Nullable special,
             int fmt, caddr_t quota_path);
#include &lt;sys/quota.h&gt;    /* Definition of Q_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_QUOTAON, type));</code></pre><h2>DESCRIPTION</h2>
<p>Turn on quotas for a filesystem.</p>
<p>The <i>fmt</i> argument is the identification number of the quota format to be used. Currently, there are three supported quota formats:</p>
<dl> 
<dt><b>QFMT_VFS_OLD</b></dt> 
<dd>The original quota format.</dd> 
<dt><b>QFMT_VFS_V0</b></dt> 
<dd>The standard VFS v0 quota format, which can handle 32-bit UIDs and GIDs and quota limits up to 2^42 bytes and 2^32 inodes.</dd> 
<dt><b>QFMT_VFS_V1</b></dt> 
<dd>A quota format that can handle 32-bit UIDs and GIDs and quota limits of 2^63 - 1 bytes and 2^63 - 1 inodes.</dd>
</dl>
<p>The <i>quota_path</i> argument points to the pathname of a file containing the quotas for the filesystem. The quota file must exist; it is normally created with the <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8) program</p>
<p>Quota information can be also stored in hidden system inodes for ext4, XFS, and other filesystems if the filesystem is configured so. In this case, there are no visible quota files and there is no need to use <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8). Quota information is always kept consistent by the filesystem and the <b>Q_QUOTAON</b> operation serves only to enable enforcement of quota limits. The presence of hidden system inodes with quota information is indicated by the <b>DQF_SYS_FILE</b> flag in the <i>dqi_flags</i> field returned by the <b><a href="/docs/linux/man/2-q_getinfo/">Q_GETINFO</a></b>(2const) operation.</p>
<p>The <b>quotactl_fd</b>() variant of this system call doesn't have the <i>quota_path</i> and <i>fmt</i> arguments, so the <b>Q_QUOTAON</b> operation of <b>quotactl_fd</b>() is only suitable for work with hidden system inodes.</p>
<p>This operation requires privilege (<b>CAP_SYS_ADMIN</b>).</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The quota file pointed to by <i>quota_path</i> exists, but is not a regular file or is not on the filesystem pointed to by <i>special</i>.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Another <b>Q_QUOTAON</b> had already been performed.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified quota file is corrupted.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The specified quota format was not found.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_quotaoff/">Q_QUOTAOFF</a></b>(2const), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8)</p>
