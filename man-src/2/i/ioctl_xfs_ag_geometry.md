---
title: "ioctl_xfs_ag_geometry(2)"
name: "ioctl_xfs_ag_geometry"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_ag_geometry/"
description: "ioctl_xfs_ag_geometry – query XFS allocation group geometry information"
---

<p>ioctl_xfs_ag_geometry – query XFS allocation group geometry information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_AG_GEOMETRY, struct xfs_ag_geometry *arg);</code></pre><h2>DESCRIPTION</h2>
<p>This XFS ioctl retrieves the geometry information for a given allocation group. The geometry information is conveyed in a structure of the following form:</p>

<pre>struct xfs_ag_geometry {
	uint32_t  ag_number;
	uint32_t  ag_length;
	uint32_t  ag_freeblks;
	uint32_t  ag_icount;
	uint32_t  ag_ifree;
	uint32_t  ag_sick;
	uint32_t  ag_checked;
	uint32_t  ag_flags;
	uint64_t  ag_reserved[12];
};</pre><dl> 
<dt><i>ag_number</i></dt> 
<dd>The caller must set this field to the index of the allocation group that the caller wishes to learn about.</dd> 
<dt><i>ag_length</i></dt> 
<dd>The length of the allocation group is returned in this field, in units of filesystem blocks.</dd> 
<dt><i>ag_freeblks</i></dt> 
<dd>The number of free blocks in the allocation group is returned in this field, in units of filesystem blocks.</dd> 
<dt><i>ag_icount</i></dt> 
<dd>The number of inode records allocated in this allocation group is returned in this field.</dd> 
<dt><i>ag_ifree</i></dt> 
<dd>The number of unused inode records (of the space allocated) in this allocation group is returned in this field.</dd> 
<dt><i>ag_flags</i></dt> 
<dd>The caller can set this field to change the operational behavior of the ioctl. Currently no flags are defined, so this field must be zero.</dd> 
<dt><i>ag_reserved</i></dt> 
<dd>All reserved fields will be set to zero on return.</dd>
</dl>
<p>The fields <i>ag_sick</i> and <i>ag_checked</i> indicate the relative health of various allocation group metadata:</p>
<dl> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>ag_sick</i>, then that piece of metadata has been observed to be damaged. The same bit will be set in <i>ag_checked</i>.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>ag_checked</i> and is not set in <i>ag_sick</i>, then that piece of metadata has been checked and is not faulty.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is not set in <i>ag_checked</i>, then no conclusion can be made.</dd>
</dl>
<p>The following flags apply to these fields:</p> <dl> 
<dt><b>XFS_AG_GEOM_SICK_SB</b></dt> 
<dd>Allocation group superblock.</dd> 
<dt><b>XFS_AG_GEOM_SICK_AGF</b></dt> 
<dd>Free space header.</dd> 
<dt><b>XFS_AG_GEOM_SICK_AGFL</b></dt> 
<dd>Free space reserve list.</dd> 
<dt><b>XFS_AG_GEOM_SICK_AGI</b></dt> 
<dd>Inode header.</dd> 
<dt><b>XFS_AG_GEOM_SICK_BNOBT</b> or <b>XFS_AG_GEOM_SICK_CNTBT</b></dt> 
<dd>Free space btrees.</dd> 
<dt><b>XFS_AG_GEOM_SICK_INOBT</b> or <b>XFS_AG_GEOM_SICK_FINOBT</b></dt> 
<dd>Inode btrees.</dd> 
<dt><b>XFS_AG_GEOM_SICK_RMAPBT</b></dt> 
<dd>Reverse mapping btree.</dd> 
<dt><b>XFS_AG_GEOM_SICK_REFCNTBT</b></dt> 
<dd>Reference count btree.</dd>
</dl> <h2>RETURN VALUE</h2>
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
