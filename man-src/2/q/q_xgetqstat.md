---
title: "Q_XGETQSTAT(2)"
name: "q_xgetqstat"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xgetqstat/"
description: "q_xgetqstat – get XFS-specific quota information"
---

<p>Q_XGETQSTAT – get XFS-specific quota information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_XGETQSTAT, type), const char *_Nullable special, 0,
             caddr_t addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETQSTAT, type), 0,
            struct fs_quota_stat *addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#define FS_QSTAT_VERSION  1  /* fs_quota_stat.qs_version */
struct fs_quota_stat {
	int8_t    qs_version;
	uint16_t  qs_flags;
	int8_t    qs_pad;
	struct fs_qfilestat  qs_uquota;
	struct fs_qfilestat  qs_gquota;
	uint32_t  qs_incoredqs;
	int32_t   qs_btimelimit;
	int32_t   qs_itimelimit;
	int32_t   qs_rtbtimelimit;
	uint16_t  qs_bwarnlimit;
	uint16_t  qs_iwarnlimit;
};
struct fs_qfilestat {
	uint64_t  qfs_ino;
	uint64_t  qfs_nblks;
	uint32_t  qfs_nextents;
};</code></pre><h2>DESCRIPTION</h2>
<p>Returns XFS filesystem-specific quota information in the <i>fs_quota_stat</i> structure pointed by <i>addr</i>.</p>
<p>This is useful for finding out how much space is used to store quota information, and also to get the quota on/off status of a given local XFS filesystem.</p> <h3>struct fs_quota_stat</h3>
<dl> 
<dt><i>.qs_version</i></dt> 
<dd>Version number for future changes.</dd> 
<dt><i>.qs_flags</i></dt> 
<dd><b>XFS_QUOTA_</b>{<b>U</b>,<b>P</b>,<b>G</b>}<b>DQ_</b>{<b>ACCT</b>,<b>ENFD</b>}</dd> 
<dt><i>.qs_pad</i></dt> 
<dd>Unused.</dd> 
<dt><i>.qs_uquota</i></dt> 
<dd>User quota storage information.</dd> 
<dt><i>.qs_gquota</i></dt> 
<dd>Group quota storage information.</dd> 
<dt><i>.qs_incoredqs</i></dt> 
<dd>Number of dquots in core.</dd> 
<dt><i>.qs_btimelimit</i></dt> 
<dd>Limit for blocks timer.</dd> 
<dt><i>.qs_itimelimit</i></dt> 
<dd>Limit for inodes timer.</dd> 
<dt><i>.qs_rtbtimelimit</i></dt> 
<dd>Limit for RT blocks timer.</dd> 
<dt><i>.qs_bwarnlimit</i></dt> 
<dd>Limit for # of warnings.</dd> 
<dt><i>.qs_iwarnlimit</i></dt> 
<dd>Limit for # of warnings.</dd>
</dl> <h3>struct fs_quota_stat</h3>
<dl> 
<dt><i>.qfs_ino</i></dt> 
<dd>Inode number.</dd> 
<dt><i>.qfs_nblks</i></dt> 
<dd>Number of BBs 512-byte-blocks.</dd> 
<dt><i>.qfs_nextents</i></dt> 
<dd>Number of extents.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2), <b><a href="/docs/linux/man/2-q_xgetqstatv/">Q_XGETQSTATV</a></b>(2const)</p>
