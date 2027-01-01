---
title: "ioctl_xfs_bulkstat(2)"
name: "ioctl_xfs_bulkstat"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_bulkstat/"
description: "ioctl_xfs_bulkstat – query information for a batch of XFS inodes"
---

<p>ioctl_xfs_bulkstat – query information for a batch of XFS inodes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_BULKSTAT, struct xfs_bulkstat_req *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Query stat information for a group of XFS inodes. This ioctl uses <b>struct xfs_bulkstat_req</b> to set up a bulk transfer from the kernel:</p>

<pre>struct xfs_bulkstat_req {
	struct xfs_bulk_ireq    hdr;
	struct xfs_bulkstat     bulkstat[];
};</pre><p>See below for the <b>xfs_bulkstat</b> structure definition.</p>

<pre>struct xfs_bulk_ireq {
	uint64_t                ino;
	uint32_t                flags;
	uint32_t                icount;
	uint32_t                ocount;
	uint32_t                agno;
	uint64_t                reserved[5];
};</pre><p><i>hdr.ino</i> should be set to the number of the first inode for which the caller wants information; or zero to start with the first inode in the filesystem; or a special value if <b>XFS_BULK_IREQ_SPECIAL</b> is set in the flags field. Note that this is a different semantic than the <b>lastip</b> in the old <b>FSBULKSTAT</b> ioctl. After the call, this value will be set to the number of the next inode for which information could supplied. This sets up the next call for an iteration loop.</p>
<p>If the <b>XFS_BULK_IREQ_SPECIAL</b> flag is set in the flags field, the <i>ino</i> field is interpreted according to the following special values:</p> <dl> 
<dt><b>XFS_BULK_IREQ_SPECIAL_ROOT</b></dt> 
<dd>Return stat information for the root directory inode.</dd>
</dl> <p><i>hdr.flags</i> is a bit set of operational flags:</p> <dl> 
<dt><b>XFS_BULK_IREQ_AGNO</b></dt> 
<dd>If this is set, the call will only return results for the allocation group (AG) set in <b>hdr.agno</b>. If <b>hdr.ino</b> is set to zero, results will be returned starting with the first inode in the AG. This flag may not be set at the same time as the <b>XFS_BULK_IREQ_SPECIAL</b> flag.</dd> 
<dt><b>XFS_BULK_IREQ_SPECIAL</b></dt> 
<dd>If this is set, results will be returned for only the special inode specified in the <b>hdr.ino</b> field. This flag may not be set at the same time as the <b>XFS_BULK_IREQ_AGNO</b> flag.</dd> 
<dt><b>XFS_BULK_IREQ_NREXT64</b></dt> 
<dd>If this is set, data fork extent count is returned via bs_extents64 field and 0 is assigned to bs_extents. Otherwise, data fork extent count is returned via bs_extents field and bs_extents64 is assigned a value of 0. In the second case, bs_extents is set to (2^31 - 1) if data fork extent count is larger than 2^31. This flag may be set independently of whether other flags have been set.</dd> 
<dt><b>XFS_BULK_IREQ_METADIR</b></dt> 
<dd>Return metadata directory tree inodes in the stat output as well. The only fields that will be populated are <i>bs_ino</i>, <i>bs_gen</i>, <i>bs_mode</i>, <i>bs_sick</i>, and <i>bs_checked.</i> All other fields, notably <i>bs_blksize</i>, will be zero.</dd>
</dl> <p><i>hdr.icount</i> is the maximum number of records to return. This should be the size of the array that comes after the header.</p>
<p><i>hdr.ocount</i> will be set to the number of records actually returned.</p>
<p><i>hdr.agno</i> is the number of the allocation group (AG) for which we want results. If the <b>XFS_BULK_IREQ_AGNO</b> flag is not set, this field is ignored.</p>
<p><i>hdr.reserved</i> must be set to zero.</p>

<p><i>bulkstat</i> is an array of <b>struct xfs_bulkstat</b> which is described below. The array must have at least <i>icount</i> elements.</p>

<pre>struct xfs_bulkstat {
	uint64_t                bs_ino;
	uint64_t                bs_size;
	uint64_t                bs_blocks;
	uint64_t                bs_xflags;
	uint64_t                bs_atime;
	uint64_t                bs_mtime;
	uint64_t                bs_ctime;
	uint64_t                bs_btime;
	uint32_t                bs_gen;
	uint32_t                bs_uid;
	uint32_t                bs_gid;
	uint32_t                bs_projectid;
	uint32_t                bs_atime_nsec;
	uint32_t                bs_mtime_nsec;
	uint32_t                bs_ctime_nsec;
	uint32_t                bs_btime_nsec;
	uint32_t                bs_blksize;
	uint32_t                bs_rdev;
	uint32_t                bs_cowextsize_blks;
	uint32_t                bs_extsize_blks;
	uint32_t                bs_nlink;
	uint32_t                bs_extents;
	uint32_t                bs_aextents;
	uint16_t                bs_version;
	uint16_t                bs_forkoff;
	uint16_t                bs_sick;
	uint16_t                bs_checked;
	uint16_t                bs_mode;
	uint16_t                bs_pad2;
	uint64_t                bs_extents64;
	uint64_t                bs_pad[6];
};</pre><p><i>bs_ino</i> is the inode number of this record.</p>
<p><i>bs_size</i> is the size of the file, in bytes.</p>
<p><i>bs_blocks</i> is the number of filesystem blocks allocated to this file, including metadata.</p>
<p><i>bs_xflags</i> tell us what extended flags are set this inode. These flags are the same values as those defined in the <b>XFS INODE FLAGS</b> section of the <b>ioctl_xfs_fsgetxattr</b>(2) manpage.</p>
<p><i>bs_atime</i> is the last time this file was accessed, in seconds.</p>
<p><i>bs_mtime</i> is the last time the contents of this file were modified, in seconds.</p>
<p><i>bs_ctime</i> is the last time this inode record was modified, in seconds.</p>
<p><i>bs_btime</i> is the time this inode record was created, in seconds.</p>
<p><i>bs_gen</i> is the generation number of the inode record.</p>
<p><i>bs_uid</i> is the user id.</p>
<p><i>bs_gid</i> is the group id.</p>
<p><i>bs_projectid</i> is the the project id.</p>
<p><i>bs_atime_nsec</i> is the nanoseconds component of the last time this file was accessed.</p>
<p><i>bs_mtime_nsec</i> is the nanoseconds component of the last time the contents of this file were modified.</p>
<p><i>bs_ctime_nsec</i> is the nanoseconds component of the last time this inode record was modified.</p>
<p><i>bs_btime_nsec</i> is the nanoseconds component of the time this inode record was created.</p>
<p><i>bs_blksize</i> is the size of a data block for this file, in units of bytes.</p>
<p><i>bs_rdev</i> is the encoded device id if this is a special file.</p>
<p><i>bs_cowextsize_blks</i> is the Copy on Write extent size hint for this file, in units of data blocks.</p>
<p><i>bs_extsize_blks</i> is the extent size hint for this file, in units of data blocks.</p>
<p><i>bs_nlink</i> is the number of hard links to this inode.</p>
<p><i>bs_extents</i> is the number of storage mappings associated with this file's data.</p>
<p><i>bs_aextents</i> is the number of storage mappings associated with this file's extended attributes.</p>
<p><i>bs_version</i> is the version of this data structure. This will be set to <i>XFS_BULKSTAT_VERSION_V5</i> by the kernel.</p>
<p><i>bs_forkoff</i> is the offset of the attribute fork in the inode record, in bytes.</p>
<p>The fields <i>bs_sick</i> and <i>bs_checked</i> indicate the relative health of various allocation group metadata. Please see the section <b>XFS INODE METADATA HEALTH REPORTING</b> for more information.</p>
<p><i>bs_mode</i> is the file type and mode.</p>
<p><i>bs_pad[7]</i> is zeroed.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>XFS INODE METADATA HEALTH REPORTING</h2>
<p>The online filesystem checking utility scans inode metadata and records what it finds in the kernel incore state. The following scheme is used for userspace to read the incore health status of an inode:</p>
<dl> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>bs_sick</i>, then that piece of metadata has been observed to be damaged. The same bit should be set in <i>bs_checked</i>.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is set in <i>bs_checked</i> but is not set in <i>bs_sick</i>, then that piece of metadata has been checked and is not faulty.</dd> 
<dt>•</dt> 
<dd>If a given sick flag is not set in <i>bs_checked</i>, then no conclusion can be made.</dd>
</dl>
<p>The following flags apply to these fields:</p> <dl> 
<dt><b>XFS_BS_SICK_INODE</b></dt> 
<dd>The inode's record itself.</dd> 
<dt><b>XFS_BS_SICK_BMBTD</b></dt> 
<dd>File data extent mappings.</dd> 
<dt><b>XFS_BS_SICK_BMBTA</b></dt> 
<dd>Extended attribute extent mappings.</dd> 
<dt><b>XFS_BS_SICK_BMBTC</b></dt> 
<dd>Copy on Write staging extent mappings.</dd> 
<dt><b>XFS_BS_SICK_DIR</b></dt> 
<dd>Directory information.</dd> 
<dt><b>XFS_BS_SICK_XATTR</b></dt> 
<dd>Extended attribute data.</dd> 
<dt><b>XFS_BS_SICK_SYMLINK</b></dt> 
<dd>Symbolic link target.</dd> 
<dt><b>XFS_BS_SICK_PARENT</b></dt> 
<dd>Parent pointers.</dd> 
<dt><b>XFS_BS_SICK_DIRTREE</b></dt> 
<dd>Directory is the source of corruption in the directory tree.</dd>
</dl> <h2>ERRORS</h2>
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
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b>ioctl_xfs_fsgetxattr</b>(2)</p>
