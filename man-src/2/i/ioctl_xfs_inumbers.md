---
title: "ioctl_xfs_inumbers(2)"
name: "ioctl_xfs_inumbers"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_inumbers/"
description: "ioctl_xfs_inumbers – query allocation information for groups of XFS inodes"
---

<p>ioctl_xfs_inumbers – query allocation information for groups of XFS inodes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_INUMBERS, struct xfs_inumbers_req *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Query inode allocation information for groups of XFS inodes. This ioctl uses <b>struct xfs_inumbers_req</b> to set up a bulk transfer from the kernel:</p>

<pre>struct xfs_inumbers_req {
	struct xfs_bulk_ireq    hdr;
	struct xfs_inumbers     inumbers[];
};</pre><p>See below for the <b>xfs_inumbers</b> structure definition.</p>

<pre>struct xfs_bulk_ireq {
	uint64_t                ino;
	uint32_t                flags;
	uint32_t                icount;
	uint32_t                ocount;
	uint32_t                agno;
	uint64_t                reserved[5];
};</pre><p><i>hdr</i> describes the information to query. The layout and behavior are documented in the <b>ioctl_xfs_bulkstat</b>(2) manpage and will not be discussed further here.</p>

<p><i>inumbers</i> is an array of <b>struct xfs_inumbers</b> which is described below. The array must have at least <i>icount</i> elements.</p>

<pre>struct xfs_inumbers {
	uint64_t                xi_startino;
	uint64_t                xi_allocmask;
	uint8_t                 xi_alloccount;
	uint8_t                 xi_version;
	uint8_t                 xi_padding[6];
};</pre><p>This structure describes inode usage information for a group of 64 consecutive inode numbers.</p>
<p><i>xi_startino</i> is the first inode number of this group.</p>
<p><i>xi_allocmask</i> is a bitmask telling which inodes in this group are allocated. To clarify, bit <b>N</b> is set if inode <b>xi_startino</b>+<b>N</b> is allocated.</p>
<p><i>xi_alloccount</i> is the number of inodes in this group that are allocated. This should be equal to popcnt(xi_allocmask).</p>
<p><i>xi_version</i> is the version of this data structure. This will be set to <i>XFS_INUMBERS_VERSION_V5</i> by the kernel.</p>
<p><i>xi_padding[6]</i> is zeroed.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The kernel was not able to copy into the userspace buffer.</dd> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One of the arguments was not valid.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to perform the query.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b>ioctl_xfs_bulkstat</b>(2).</p>
