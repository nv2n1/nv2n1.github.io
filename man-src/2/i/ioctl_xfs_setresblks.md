---
title: "ioctl_xfs_setresblks(2)"
name: "ioctl_xfs_setresblks"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_setresblks/"
description: "ioctl_xfs_getresblks – query and set XFS free space reservation information"
---

<p>ioctl_xfs_getresblks – query and set XFS free space reservation information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_GET_RESBLKS, struct xfs_fsop_resblks *arg);
int ioctl(int fd, XFS_IOC_SET_RESBLKS, struct xfs_fsop_resblks *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Query or set the free space reservation information. These blocks are reserved by the filesystem as a final attempt to prevent metadata update failures due to insufficient space. Only the system administrator can use these ioctls, because overriding the defaults is extremely dangerous.</p>
<p>This functionality is intended only for use by XFS filesystem developers.</p>
<p>The reservation information is conveyed in a structure of the following form:</p>

<pre>struct xfs_fsop_resblks {
	__u64  resblks;
	__u64  resblks_avail;
};</pre><p><i>resblks</i> is the number of blocks that the filesystem will try to maintain to prevent critical out of space situations.</p>
<p><i>resblks_avail</i> is the number of reserved blocks remaining.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified allocation group number is not valid for this filesystem.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Caller does not have permission to call this ioctl.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
