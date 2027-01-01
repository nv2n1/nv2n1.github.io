---
title: "ioctl_xfs_fsgeometry(2)"
name: "ioctl_xfs_fsgeometry"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_fsgeometry/"
description: "ioctl_xfs_fsgeometry – report XFS filesystem layout and features"
---

<p>ioctl_xfs_fsgeometry – report XFS filesystem layout and features</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_FSGEOMETRY, struct xfs_fsop_geom *arg);
int ioctl(int fd, XFS_IOC_FSGEOMETRY_V4, struct xfs_fsop_geom_v4 *arg);
int ioctl(int fd, XFS_IOC_FSGEOMETRY_V1, struct xfs_fsop_geom_v1 *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Report the details of an XFS filesystem layout, features, and other descriptive items. This information is conveyed in a structure of the following form:</p>

<pre>struct xfs_fsop_geom {
	__u32         blocksize;
	__u32         rtextsize;
	__u32         agblocks;
	__u32         agcount;
	__u32         logblocks;
	__u32         sectsize;
	__u32         inodesize;
	__u32         imaxpct;
	__u64         datablocks;
	__u64         rtblocks;
	__u64         rtextents;
	__u64         logstart;
	unsigned char uuid[16];
	__u32         sunit;
	__u32         swidth;
	__s32         version;
	__u32         flags;
	__u32         logsectsize;
	__u32         rtsectsize;
	__u32         dirblocksize;
	/* struct xfs_fsop_geom_v1 stops here. */
	__u32         logsunit;
	/* struct xfs_fsop_geom_v4 stops here. */
	__u32         sick;
	__u32         checked;
	__u64         rgextents;
	__u64	      rtstart;
	__u64         rtreserved;
	__u64         reserved[14];
};</pre><p><i>blocksize</i> is the size of a fundamental filesystem block, in bytes.</p>
<p><i>rtextsize</i> is the size of an extent on the realtime volume, in bytes.</p>
<p><i>agblocks</i> is the size of an allocation group, in units of filesystem blocks.</p>
<p><i>agcount</i> is the number of allocation groups in the filesystem.</p>
<p><i>logblocks</i> is the size of the log, in units of filesystem blocks.</p>
<p><i>sectsize</i> is the smallest amount of data that can be written to the data device atomically, in bytes.</p>
<p><i>inodesize</i> is the size of an inode record, in bytes.</p>
<p><i>imaxpct</i> is the maximum percentage of the filesystem that can be allocated to inode record blocks.</p>
<p><i>datablocks</i> is the size of the data device, in units of filesystem blocks.</p>
<p><i>rtblocks</i> is the size of the realtime device, in units of filesystem blocks.</p>
<p><i>rtextents</i> is the number of extents that can be allocated on the realtime device.</p>
<p><i>logstart</i> is the start of the log, in units of filesystem blocks. If the filesystem has an external log, this will be zero.</p>
<p><i>uuid</i> is the universal unique identifier of the filesystem.</p>
<p><i>sunit</i> is what the filesystem has been told is the size of a RAID stripe unit on the underlying data device, in filesystem blocks.</p>
<p><i>swidth</i> is what the filesystem has been told is the width of a RAID stripe on the underlying data device, in units of RAID stripe units.</p>
<p><i>version</i> is the version of this structure. This value will be XFS_FSOP_GEOM_VERSION.</p>
<p><i>flags</i> tell us what features are enabled on the filesystem. Refer to the section <b>FILESYSTEM FEATURE FLAGS</b> below for more information about each feature.</p>
<p><i>logsectsize</i> is the smallest amount of data that can be written to the log device atomically, in bytes.</p>
<p><i>rtsectsize</i> is the smallest amount of data that can be written to the realtime device atomically, in bytes.</p>
<p><i>dirblocksize</i> is the size of directory blocks, in bytes.</p>
<p><i>logsunit</i> is what the filesystem has been told is the size of a RAID stripe unit on the underlying log device, in filesystem blocks. This field is meaningful only if the flag <b>XFS_FSOP_GEOM_FLAGS_LOGV2</b> is set.</p>
<p>The fields <i>sick</i> and <i>checked</i> indicate the relative health of various whole-filesystem metadata. Please see the section <b>XFS METADATA HEALTH REPORTING</b> for more details.</p>
<p><i>rgextents</i> Is the number of RT extents in each rtgroup.</p>
<p><i>rtstart</i> Start of the internal RT device in fsblocks. 0 if an external RT device is used. This field is meaningful only if the flag <b>XFS_FSOP_GEOM_FLAGS_ZONED</b> is set.</p>
<p><i>rtreserved</i> The amount of space in the realtime section that is reserved for internal use by garbage collection and reorganization algorithms in fsblocks. This field is meaningful only if the flag <b>XFS_FSOP_GEOM_FLAGS_ZONED</b> is set.</p>
<p><i>reserved</i> is set to zero.</p> <h2>FILESYSTEM FEATURE FLAGS</h2>
<p>Filesystem features are reported to userspace as a combination the following flags:</p>
<dl> 
<dt><b>XFS_FSOP_GEOM_FLAGS_ATTR</b></dt> 
<dd>Extended attributes are present.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_NLINK</b></dt> 
<dd>Files on this filesystem support up to 2^32 hard links. If this flag is not set, files on this filesystem support only up to 2^16 hard links.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_QUOTA</b></dt> 
<dd>Quotas are enabled.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_IALIGN</b></dt> 
<dd>Inodes are aligned for better performance.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_DALIGN</b></dt> 
<dd>Filesystem tries to align data block allocations to RAID stripe units for better performance.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_SHARED</b></dt> 
<dd>Unused.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_EXTFLG</b></dt> 
<dd>Filesystem supports unwritten extents.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_DIRV2</b></dt> 
<dd>Directories are in version 2 format and maintain free space data for better performance. Version 1 format directories are no longer supported.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_LOGV2</b></dt> 
<dd>Log uses the V2 format.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_SECTOR</b></dt> 
<dd>The log device has a sector size larger than 512 bytes.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_ATTR2</b></dt> 
<dd>Filesystem contains V2 extended attributes.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_PROJID32</b></dt> 
<dd>Project IDs can be as large as 2^32. If this flag is not set, the filesystem supports only 2^16 project IDs.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_DIRV2CI</b></dt> 
<dd>Case-insensitive lookups are supported on directories.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_LAZYSB</b></dt> 
<dd>On-disk superblock counters are updated only at unmount time.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_V5SB</b></dt> 
<dd>Metadata blocks are self describing and contain checksums.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_FTYPE</b></dt> 
<dd>Directories contain inode types in directory entries.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_FINOBT</b></dt> 
<dd>Filesystem maintains an index of free inodes.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_SPINODES</b></dt> 
<dd>Filesystem may allocate discontiguous inode chunks when free space is fragmented.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_RMAPBT</b></dt> 
<dd>Filesystem stores reverse mappings of blocks to owners.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_REFLINK</b></dt> 
<dd>Filesystem supports sharing blocks between files.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_EXCHANGE_RANGE</b></dt> 
<dd>Filesystem can exchange file contents atomically via XFS_IOC_EXCHANGE_RANGE.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_METADIR</b></dt> 
<dd>Filesystem contains a metadata directory tree.</dd> 
<dt><b>XFS_FSOP_GEOM_FLAGS_ZONED</b></dt> 
<dd>Filesystem uses the zoned allocator for the RT device.</dd>
</dl> <h2>XFS METADATA HEALTH REPORTING</h2>
<p>The online filesystem checking utility scans metadata and records what it finds in the kernel incore state. The following scheme is used for userspace to read the incore health status of the filesystem:</p>

<dl> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>sick</i>, then that piece of metadata has been observed to be damaged. The same bit should be set in <i>checked</i>.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>checked</i> but is not set in <i>sick</i>, then that piece of metadata has been checked and is not faulty.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is not set in <i>checked</i>, then no conclusion can be made.</dd>
</dl>
<p>The following flags apply to these fields:</p> <dl> 
<dt><b>XFS_FSOP_GEOM_SICK_COUNTERS</b></dt> 
<dd>Inode and space summary counters.</dd> 
<dt><b>XFS_FSOP_GEOM_SICK_UQUOTA</b></dt> 
<dd>User quota information.</dd> 
<dt><b>XFS_FSOP_GEOM_SICK_GQUOTA</b></dt> 
<dd>Group quota information.</dd> 
<dt><b>XFS_FSOP_GEOM_SICK_PQUOTA</b></dt> 
<dd>Project quota information.</dd> 
<dt><b>XFS_FSOP_GEOM_SICK_RT_BITMAP</b></dt> 
<dd>Free space bitmap for the realtime device.</dd> 
<dt><b>XFS_FSOP_GEOM_SICK_RT_SUMMARY</b></dt> 
<dd>Free space summary for the realtime device.</dd> 
<dt><b>XFS_FSOP_GEOM_SICK_QUOTACHECK</b></dt> 
<dd>Quota resource usage counters.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The kernel was not able to copy into the userspace buffer.</dd> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
