---
title: "quotactl_fd(2)"
name: "quotactl_fd"
section: "2"
letter: "q"
url: "/docs/linux/man/2-quotactl_fd/"
description: "quotactl, quotactl_fd – manipulate disk quotas"
---

<p>quotactl, quotactl_fd – manipulate disk quotas</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt; /* Definition of Q_X* and XFS_QUOTA_* constants
                        (or &lt;linux/dqblk_xfs.h&gt;; see NOTES) */
#include &lt;sys/quota.h&gt;
int quotactl(int op, const char *_Nullable special, int id,
             caddr_t addr);
#include &lt;xfs/xqm.h&gt; /* Definition of Q_X* and XFS_QUOTA_* constants
                        (or &lt;linux/dqblk_xfs.h&gt;; see NOTES) */
#include &lt;sys/syscall.h&gt;    /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, int op, int id, caddr_t addr);</code></pre><h2>DESCRIPTION</h2>
<p>The quota system can be used to set per-user, per-group, and per-project limits on the amount of disk space used on a filesystem. For each user and/or group, a soft limit and a hard limit can be set for each filesystem. The hard limit can't be exceeded. The soft limit can be exceeded, but warnings will ensue. Moreover, the user can't exceed the soft limit for more than grace period duration (one week by default) at a time; after this, the soft limit counts as a hard limit.</p>
<p>The <b>quotactl</b>() and <b>quotactl_fd</b>() calls manipulate disk quotas. The difference between these functions is the way the filesystem being manipulated is specified, see description of the arguments below. See NOTES for why one variant might be preferred over the other.</p>
<p>The <i>op</i> argument indicates an operation to be applied to the user or group ID specified in <i>id</i>. To initialize the <i>op</i> argument, use the <i>QCMD(subop, type)</i> macro. The <i>type</i> value is either <b>USRQUOTA</b>, for user quotas, <b>GRPQUOTA</b>, for group quotas, or (since Linux 4.1) <b>PRJQUOTA</b>, for project quotas. The <i>subop</i> value is described below.</p>
<p>For <b>quotactl</b>(), the <i>special</i> argument is a pointer to a null-terminated string containing the pathname of the (mounted) block special device for the filesystem being manipulated.</p>
<p>For <b>quotactl_fd</b>(), the <i>fd</i> argument is a file descriptor (which may be opened with the <b>O_PATH</b> flag) referring to a file or directory on the filesystem being manipulated.</p>
<p>The <i>addr</i> argument is the address of an optional, operation-specific, data structure that is copied in or out of the system. The interpretation of <i>addr</i> is given with each operation below.</p>
<p>The <i>subop</i> value is one of the following operations:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-q_quotaon/">Q_QUOTAON</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_quotaoff/">Q_QUOTAOFF</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_getquota/">Q_GETQUOTA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_getnextquota/">Q_GETNEXTQUOTA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_setquota/">Q_SETQUOTA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_getinfo/">Q_GETINFO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_setinfo/">Q_SETINFO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_getfmt/">Q_GETFMT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_sync/">Q_SYNC</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_getstats/">Q_GETSTATS</a></b>(2const)</dt> 

</dl>
<p>For XFS filesystems making use of the XFS Quota Manager (XQM), the above operations are bypassed and the following operations are used:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-q_xquotaon/">Q_XQUOTAON</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xquotaoff/">Q_XQUOTAOFF</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xgetquota/">Q_XGETQUOTA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xgetnextquota/">Q_XGETNEXTQUOTA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xsetqlim/">Q_XSETQLIM</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xgetqstat/">Q_XGETQSTAT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xgetqstatv/">Q_XGETQSTATV</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xquotarm/">Q_XQUOTARM</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-q_xquotasync/">Q_XQUOTASYNC</a></b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>addr</i> or <i>special</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> or <i>type</i> is invalid.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The file specified by <i>special</i> or <i>addr</i> does not exist.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The kernel has not been compiled with the <b>CONFIG_QUOTA</b> option.</dd> 
<dt><b>ENOTBLK</b></dt> 
<dd><i>special</i> is not a block device.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller lacked the required privilege (<b>CAP_SYS_ADMIN</b>) for the specified operation.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No disk quota is found for the indicated user. Quotas have not been turned on for this filesystem.</dd>
</dl> <h2>NOTES</h2> <h3>Alternative XFS header</h3>
<p>Instead of <i>&lt;xfs/xqm.h&gt;</i> one can use <i>&lt;linux/dqblk_xfs.h&gt;</i>, taking into account that there are several naming discrepancies:</p>
<dl> 
<dt>•</dt> 
<dd>Quota enabling flags (of format <b>XFS_QUOTA_[UGP]DQ_{ACCT,ENFD}</b>) are defined without a leading &quot;X&quot;, as <b>FS_QUOTA_[UGP]DQ_{ACCT,ENFD}</b>.</dd> 
<dt>•</dt> 
<dd>The same is true for <b>XFS_{USER,GROUP,PROJ}_QUOTA</b> quota type flags, which are defined as <b>FS_{USER,GROUP,PROJ}_QUOTA</b>.</dd> 
<dt>•</dt> 
<dd>The <i>dqblk_xfs.h</i> header file defines its own <b>XQM_USRQUOTA</b>, <b>XQM_GRPQUOTA</b>, and <b>XQM_PRJQUOTA</b> constants for the available quota types, but their values are the same as for constants without the <b>XQM_</b> prefix.</dd>
</dl> <h3>quotactl() versus quotactl_fd()</h3>
<p>The original <b>quotactl</b>() variant of this system call requires specifying the block device containing the filesystem to operate on. This makes it impossible to use in cases where the filesystem has no backing block device (e.g., tmpfs). Even when the block device does exist, it might be difficult to locate (requires scanning <i>/proc/self/mounts</i> and even some filesystem-specific parsing in the case of, for example, bcachefs). <b>quotactl_fd</b>() instead works on the mount point, which avoids this limitation and is simpler to use (since the filesystem to manipulate is typically specified by its mount point anyway).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>quotactl_fd</b>()</dt> 
<dd>Linux 5.14.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8)</p>
