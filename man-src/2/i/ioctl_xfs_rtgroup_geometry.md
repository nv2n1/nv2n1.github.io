---
title: "ioctl_xfs_rtgroup_geometry(2)"
name: "ioctl_xfs_rtgroup_geometry"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_rtgroup_geometry/"
description: "ioctl_xfs_rtgroup_geometry – query XFS realtime group geometry information"
---

<p>ioctl_xfs_rtgroup_geometry – query XFS realtime group geometry information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_RTGROUP_GEOMETRY, struct xfs_rtgroup_geometry *arg);</code></pre><h2>DESCRIPTION</h2>
<p>This XFS ioctl retrieves the geometry information for a given realtime group. The geometry information is conveyed in a structure of the following form:</p>

<pre>struct xfs_rtgroup_geometry {
	__u32  rg_number;
	__u32  rg_length;
	__u32  rg_sick;
	__u32  rg_checked;
	__u32  rg_flags;
	__u32  rg_reserved[27];
};</pre><dl> 
<dt><i>rg_number</i></dt> 
<dd>The caller must set this field to the index of the realtime group that the caller wishes to learn about.</dd> 
<dt><i>rg_length</i></dt> 
<dd>The length of the realtime group is returned in this field, in units of filesystem blocks. <i>rg_flags</i> The caller can set this field to change the operational behavior of the ioctl. Currently no flags are defined, so this field must be zero.</dd> 
<dt><i>rg_reserved</i> and <i>rg_pad</i></dt> 
<dd>All reserved fields will be set to zero on return.</dd>
</dl>
<p>The fields <i>rg_sick</i> and <i>rg_checked</i> indicate the relative health of various realtime group metadata:</p>
<dl> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>rg_sick</i>, then that piece of metadata has been observed to be damaged. The same bit will be set in <i>rg_checked</i>.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>rg_checked</i> and is not set in <i>rg_sick</i>, then that piece of metadata has been checked and is not faulty.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is not set in <i>rg_checked</i>, then no conclusion can be made.</dd>
</dl>
<p>The following flags apply to these fields:</p> <dl> 
<dt><b>XFS_RTGROUP_GEOM_SICK_SUPER</b></dt> 
<dd>Realtime group superblock.</dd> 
<dt><b>XFS_RTGROUP_GEOM_SICK_BITMAP</b></dt> 
<dd>Realtime bitmap for this group.</dd> 
<dt><b>XFS_RTGROUP_GEOM_SICK_SUMMARY</b></dt> 
<dd>Realtime summary for this group.</dd> 
<dt><b>XFS_RTGROUP_GEOM_SICK_RTRMAPBT</b></dt> 
<dd>Reverse mapping btree for this group.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified realtime group number is not valid for this filesystem.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
