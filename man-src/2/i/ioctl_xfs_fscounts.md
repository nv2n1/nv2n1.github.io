---
title: "ioctl_xfs_fscounts(2)"
name: "ioctl_xfs_fscounts"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_fscounts/"
description: "ioctl_xfs_fscounts – query XFS summary counter information"
---

<p>ioctl_xfs_fscounts – query XFS summary counter information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_FSCOUNTS, struct xfs_fsop_counts *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Query the raw filesystem summary counters. Unlike <b><a href="/docs/linux/man/3-statvfs/">statvfs</a></b>(3), the values returned here are the raw values, which do not reflect any alterations or limits set by project quotas. The counter information is conveyed in a structure of the following form:</p>

<pre>struct xfs_fsop_counts {
	__u64   freedata;
	__u64   freertx;
	__u64   freeino;
	__u64   allocino;
};</pre><p>The fields of this structure are as follows:</p>
<p><i>freedata</i> is the number of free filesystem blocks on the data device.</p>
<p><i>freertx</i> is the number of free extents on the realtime device.</p>
<p><i>freeino</i> is the number of inode records that are not in use within the space that has been allocated for them.</p>
<p><i>allocino</i> is the number of inode records for which space has been allocated.</p> <h2>RETURN VALUE</h2>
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
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
