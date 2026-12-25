---
title: "Q_XGETQSTATV(2)"
name: "q_xgetqstatv"
section: "2"
letter: "q"
url: "/docs/linux/man/2-q_xgetqstatv/"
description: "q_xgetqstatv – get XFS-specific quota information"
---

<p>Q_XGETQSTATV – get XFS-specific quota information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xqm.h&gt;      /* See quotactl(2) */
#include &lt;sys/quota.h&gt;
int quotactl(QCMD(Q_XGETQSTATV, type), const char *_Nullable special, 0,
             caddr_t addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_quotactl_fd, int fd, QCMD(Q_XGETQSTATV, type), 0,
            struct fs_quota_statv *addr);
#include &lt;xfs/xqm.h&gt;      /* See quotactl_fd(2) */
#define FS_QSTATV_VERSION1  1
struct fs_quota_statv {
	int8_t    qs_version;
	uint8_t   qs_pad1;
	uint16_t  qs_flags;
	uint32_t  qs_incoredqs;
	struct fs_qfilestatv  qs_uquota;
	struct fs_qfilestatv  qs_gquota;
	struct fs_qfilestatv  qs_pquota;
	int32_t   qs_btimelimit;
	int32_t   qs_itimelimit;
	int32_t   qs_rtbtimelimit;
	uint16_t  qs_bwarnlimit;
	uint16_t  qs_iwarnlimit;
	uint64_t  qs_pad2[8];
};
struct fs_qfilestatv {
	uint64_t  qfs_ino;
	uint64_t  qfs_nblks;
	uint32_t  qfs_nextents;
	uint32_t  qfs_pad;
};</code></pre><h2>DESCRIPTION</h2>
<p>Returns XFS filesystem-specific quota information in the <i>fs_quota_statv</i> pointed to by <i>addr</i>.</p>
<p>This version of the operation (compared to <b><a href="/docs/linux/man/2-q_xgetqstat/">Q_XGETQSTAT</a></b>(2const)) uses a structure with proper versioning support, along with appropriate layout (all fields are naturally aligned) and padding to avoiding special compat handling; it also provides the ability to get statistics regarding the project quota file.</p> <h3>struct fs_quota_statv</h3>
<dl> 
<dt><i>.qs_version</i></dt> 
<dd>This field should be filled with the version of the structure supported by the callee (for now, only <i>FS_QSTAT_VERSION1</i> is supported). The kernel will fill the structure in accordance with the version provided.</dd> 
<dt><i>.qs_pad1</i></dt> 
<dd>Pad for 16-bit alignment.</dd> 
<dt><i>.qs_flags</i></dt> 
<dd><b>XFS_QUOTA_</b><i>*</i> flags.</dd> 
<dt><i>.qs_incoredqs</i></dt> 
<dd>Number of dquots incore.</dd> 
<dt><i>.qs_uquota</i></dt> 
<dd>User quota information.</dd> 
<dt><i>.qs_gquota</i></dt> 
<dd>Group quota information.</dd> 
<dt><i>.qs_pquota</i></dt> 
<dd>Project quota information.</dd> 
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
<dt><i>.qs_pad2</i></dt> 
<dd>For future proofing.</dd>
</dl> <h3>struct fs_qfilestatv</h3>
<dl> 
<dt><i>.qfs_ino</i></dt> 
<dd>Inode number.</dd> 
<dt><i>.qfs_nblks</i></dt> 
<dd>Number of BBs 512-byte-blocks.</dd> 
<dt><i>.qfs_nextents</i></dt> 
<dd>Number of extents.</dd> 
<dt><i>.qfs_pad</i></dt> 
<dd>Pad for 8-byte alignment.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/2-quotactl_fd/">quotactl_fd</a></b>(2)</p>
