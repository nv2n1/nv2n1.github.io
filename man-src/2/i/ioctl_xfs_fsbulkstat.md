---
title: "ioctl_xfs_fsbulkstat(2)"
name: "ioctl_xfs_fsbulkstat"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_fsbulkstat/"
description: "ioctl_xfs_fsbulkstat – query information for a batch of XFS inodes"
---

<p>ioctl_xfs_fsbulkstat – query information for a batch of XFS inodes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_FSBULKSTAT, struct xfs_fsop_bulkreq *arg);
int ioctl(int fd, XFS_IOC_FSBULKSTAT_SINGLE, struct xfs_fsop_bulkreq *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Query stat information for a group of XFS inodes.</p>
<p>NOTE: This ioctl has been superseded. Please see the <b>ioctl_xfs_bulkstat</b>(2) manpage for information about its replacement.</p>
<p>These ioctls use <b>struct xfs_fsop_bulkreq</b> to set up a bulk transfer with the kernel:</p>

<pre>struct xfs_fsop_bulkreq {
	__u64             *lastip;
	__s32             count;
	void              *ubuffer;
	__s32             *ocount;
};</pre><p><i>lastip</i> points to a value that will receive the number of the &quot;last inode.&quot; This cannot be NULL. For <b>FSBULKSTAT</b>, this should be set to one less than the number of the first inode for which the caller wants information, or zero to start with the first inode in the filesystem. For <b>FSBULKSTAT_SINGLE</b>, this should be set to the number of the inode for which the caller wants information. After the call, this value will be set to the number of the last inode for which information was supplied. This field will not be updated if <i>ocount</i> is NULL.</p>
<p><i>count</i> is the number of elements in the <b>ubuffer</b> array and therefore the number of inodes for which to return stat information. This value must be set to 1 for <b>FSBULKSTAT_SINGLE</b>.</p>
<p><i>ocount</i> points to a value that will receive the number of records returned. If this value is NULL, then neither <i>ocount</i> nor <i>lastip</i> will be updated.</p>
<p><i>ubuffer</i> points to a memory buffer into which inode stat information will be copied. This buffer must be an array of <b>struct xfs_bstat</b> which is described below. The array must have at least <i>count</i> elements.</p>

<pre>struct xfs_bstat {
	__u64             bs_ino;
	__u16             bs_mode;
	__u16             bs_nlink;
	__u32             bs_uid;
	__u32             bs_gid;
	__u32             bs_rdev;
	__s32             bs_blksize;
	__s64             bs_size;
	struct xfs_bstime bs_atime;
	struct xfs_bstime bs_mtime;
	struct xfs_bstime bs_ctime;
	int64_t           bs_blocks;
	__u32             bs_xflags;
	__s32             bs_extsize;
	__s32             bs_extents;
	__u32             bs_gen;
	__u16             bs_projid_lo;
	__u16             bs_forkoff;
	__u16             bs_projid_hi;
	uint16_t          bs_sick;
	uint16_t          bs_checked;
	unsigned char     bs_pad[2];
	__u32             bs_cowextsize;
	__u32             bs_dmevmask;
	__u16             bs_dmstate;
	__u16             bs_aextents;
};</pre><p>The structure members are as follows:</p>
<p><i>bs_ino</i> is the inode number for this record.</p>
<p><i>bs_mode</i> is the file type and mode.</p>
<p><i>bs_nlink</i> is the number of hard links to this inode.</p>
<p><i>bs_uid</i> is the user id.</p>
<p><i>bs_gid</i> is the group id.</p>
<p><i>bs_rdev</i> is the encoded device id if this is a special file.</p>
<p><i>bs_blksize</i> is the size of a data block for this file, in units of bytes.</p>
<p><i>bs_size</i> is the size of the file, in bytes.</p>
<p><i>bs_atime</i> is the last time this file was accessed.</p>
<p><i>bs_mtime</i> is the last time the contents of this file were modified.</p>
<p><i>bs_ctime</i> is the last time this inode record was modified.</p>
<p><i>bs_blocks</i> is the number of filesystem blocks allocated to this file, including metadata.</p>
<p><i>bs_xflags</i> contains the extended flags that are set on this inode. These flags are the same values as those defined in the <b>XFS INODE FLAGS</b> section of the <b>ioctl_xfs_fsgetxattr</b>(2) manpage.</p>

<p><i>bs_extsize</i> is the extent size hint for this file, in bytes.</p>
<p><i>bs_extents</i> is the number of storage mappings associated with this file's data.</p>
<p><i>bs_gen</i> is the generation number of the inode record.</p>
<p><i>bs_projid_lo</i> is the lower 16-bits of the project id.</p>
<p><i>bs_forkoff</i> is the offset of the attribute fork in the inode record, in bytes.</p>
<p><i>bs_projid_hi</i> is the upper 16-bits of the project id.</p>
<p><i>bs_pad[6]</i> is zeroed.</p>
<p><i>bs_cowextsize</i> is the Copy on Write extent size hint for this file, in bytes.</p>
<p><i>bs_dmevmask</i> is unused on Linux.</p>
<p><i>bs_dmstate</i> is unused on Linux.</p>
<p><i>bs_aextents</i> is the number of storage mappings associated with this file's extended attributes.</p>
<p>The fields <i>bs_sick</i> and <i>bs_checked</i> indicate the relative health of various inode metadata:</p>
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
</dl> <h2>RETURN VALUE</h2>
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
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b>ioctl_xfs_fsgetxattr</b>(2)</p>
