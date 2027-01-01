---
title: "ioctl_xfs_scrub_metadata(2)"
name: "ioctl_xfs_scrub_metadata"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_scrub_metadata/"
description: "ioctl_xfs_scrub_metadata – check XFS filesystem metadata"
---

<p>ioctl_xfs_scrub_metadata – check XFS filesystem metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int dest_fd, XFS_IOC_SCRUB_METADATA, struct xfs_scrub_metadata *arg);</code></pre><h2>DESCRIPTION</h2>
<p>This XFS ioctl asks the kernel driver to examine a piece of filesystem metadata for errors or suboptimal metadata. Examination includes running metadata verifiers, checking records for obviously incorrect or impossible values, and cross-referencing each record with any other available metadata in the filesystem. This ioctl can also try to repair or optimize metadata, though this may block normal filesystem operations for a long period of time. The type and location of the metadata to scrub is conveyed in a structure of the following form:</p>

<pre>struct xfs_scrub_metadata {
	__u32 sm_type;
	__u32 sm_flags;
	__u64 sm_ino;
	__u32 sm_gen;
	__u32 sm_agno;
	__u64 sm_reserved[5];
};</pre><p>The field <i>sm_reserved</i> must be zero.</p>
<p>The field <i>sm_type</i> indicates the type of metadata to check:</p> <dl> 
<dt><b>XFS_SCRUB_TYPE_PROBE</b></dt> 
<dd>Probe the kernel to see if it is willing to try to check or repair this filesystem. <b>sm_agno</b>, <b>sm_ino</b>, and <b>sm_gen</b> must be zero.  </dd>
</dl>

<pre><b>XFS_SCRUB_TYPE_SB</b>
<b>XFS_SCRUB_TYPE_AGF</b>
<b>XFS_SCRUB_TYPE_AGFL</b></pre>
<dl> 
<dt><b>XFS_SCRUB_TYPE_AGI</b></dt> 
<dd>Examine a given allocation group's superblock, free space header, free block list, or inode header, respectively. Headers are checked for obviously incorrect values and cross-referenced against the allocation group's metadata btrees, if possible. The allocation group number must be given in <b>sm_agno</b>. <b>sm_ino</b> and <b>sm_gen</b> must be zero.  </dd>
</dl>

<pre><b>XFS_SCRUB_TYPE_BNOBT</b>
<b>XFS_SCRUB_TYPE_CNTBT</b>
<b>XFS_SCRUB_TYPE_INOBT</b>
<b>XFS_SCRUB_TYPE_FINOBT</b>
<b>XFS_SCRUB_TYPE_RMAPBT</b></pre>
<dl> 
<dt><b>XFS_SCRUB_TYPE_REFCNTBT</b></dt> 
<dd>Examine a given allocation group's two free space btrees, two inode btrees, reverse mapping btrees, or reference count btrees, respectively. Records are checked for obviously incorrect values and cross-referenced with other allocation group metadata records to ensure that there are no conflicts. The allocation group number must be given in <b>sm_agno</b>. <b>sm_ino</b> and <b>sm_gen</b> must be zero.  </dd> 
<dt><b>XFS_SCRUB_TYPE_RGSUPER</b></dt> 
<dd>Examine a given realtime allocation group's superblock. The realtime allocation group number must be given in <i>sm_agno</i>. <i>sm_ino</i> and <i>sm_gen</i> must be zero.  </dd> 
<dt><b>XFS_SCRUB_TYPE_INODE</b></dt> 
<dd>Examine a given inode record for obviously incorrect values and discrepancies with the rest of filesystem metadata. Parent pointers are checked for impossible inode values and are then followed up to the parent directory to ensure that the linkage is correct. The inode to examine may be specified either through <b>sm_ino</b> and <b>sm_gen</b>; if not specified, then the file described by <b>dest_fd</b> will be examined. <b>sm_agno</b> must be zero.  </dd>
</dl>

<pre><b>XFS_SCRUB_TYPE_BMBTD</b>
<b>XFS_SCRUB_TYPE_BMBTA</b></pre>
<dl> 
<dt><b>XFS_SCRUB_TYPE_BMBTC</b></dt> 
<dd>Examine a given inode's data block map, extended attribute block map, or copy on write block map. Inode records are examined for obviously incorrect values and discrepancies with the three block map types. The block maps are checked for obviously wrong values and cross-referenced with the allocation group space extent metadata for discrepancies. The inode to examine can be specified in the same manner as <b>XFS_SCRUB_TYPE_INODE</b>.  </dd> 
<dt><b>XFS_SCRUB_TYPE_XATTR</b></dt> 
<dd>Examine the extended attribute records and indices of a given inode for incorrect pointers and other signs of damage. The inode to examine can be specified in the same manner as <b>XFS_SCRUB_TYPE_INODE</b>.  </dd> 
<dt><b>XFS_SCRUB_TYPE_DIR</b></dt> 
<dd>Examine the entries in a given directory for invalid data or dangling pointers. If the filesystem supports directory parent pointers, each entry will be checked to confirm that the child file has a matching parent pointer. The directory to examine can be specified in the same manner as <b>XFS_SCRUB_TYPE_INODE</b>.  </dd> 
<dt><b>XFS_SCRUB_TYPE_PARENT</b></dt> 
<dd>For filesystems that support directory parent pointers, this scrubber examines all the parent pointers attached to a file and confirms that the parent directory has an entry matching the parent pointer. For filesystems that do not support directory parent pointers, this scrubber checks that a subdirectory's dotdot entry points to a directory with an entry that points back to the subdirectory. The inode to examine can be specified in the same manner as <b>XFS_SCRUB_TYPE_INODE</b>.  </dd> 
<dt><b>XFS_SCRUB_TYPE_DIRTREE</b></dt> 
<dd>This scrubber looks for problems in the directory tree structure such as loops and directories accessible through more than one path. Problems are detected by walking parent pointers upwards towards the root. Loops are detected by comparing the parent directory at each step against the directories already examined. Directories with multiple paths are detected by counting the parent pointers attached to a directory. Non-directories do not have links pointing away from the directory tree root and can be skipped. The directory to examine can be specified in the same manner as <b>XFS_SCRUB_TYPE_INODE</b>.  </dd> 
<dt><b>XFS_SCRUB_TYPE_SYMLINK</b></dt> 
<dd>Examine the target of a symbolic link for obvious pathname problems. The link to examine can be specified in the same manner as <b>XFS_SCRUB_TYPE_INODE</b>.  </dd>
</dl>

<pre><b>XFS_SCRUB_TYPE_RTBITMAP</b>
<b>XFS_SCRUB_TYPE_RTSUM</b>
<b>XFS_SCRUB_TYPE_RTRMAPBT</b></pre>
<dl> 
<dt><b>XFS_SCRUB_TYPE_RTREFCBT</b></dt> 
<dd>Examine a given realtime allocation group's free space bitmap, summary file, reverse mapping btree, or reference count btree, respectively.  </dd>
</dl>

<pre><b>XFS_SCRUB_TYPE_UQUOTA</b>
<b>XFS_SCRUB_TYPE_GQUOTA</b></pre>
<dl> 
<dt><b>XFS_SCRUB_TYPE_PQUOTA</b></dt> 
<dd>Examine all user, group, or project quota records for corruption.  </dd> 
<dt><b>XFS_SCRUB_TYPE_FSCOUNTERS</b></dt> 
<dd>Examine all filesystem summary counters (free blocks, inode count, free inode count) for errors.  </dd> 
<dt><b>XFS_SCRUB_TYPE_NLINKS</b></dt> 
<dd>Scan all inodes in the filesystem to verify each file's link count.  </dd> 
<dt><b>XFS_SCRUB_TYPE_HEALTHY</b></dt> 
<dd>Mark everything healthy after a clean scrub run. This clears out all the indirect health problem markers that might remain in the system.  </dd> 
<dt><b>XFS_SCRUB_TYPE_METAPATH</b></dt> 
<dd>Check that a metadata directory path actually points to the active metadata inode. Metadata inodes are usually cached for the duration of the mount, so this scrubber ensures that the same inode will still be reachable after an unmount and mount cycle. Discrepancies can happen if the directory or parent pointer scrubbers rebuild a metadata directory but lose a link in the process. The <b>sm_ino</b> field should be passed one of the following special values to communicate which path to check:  </dd>
</dl> <dl> 
<dt><b>XFS_SCRUB_METAPATH_RTDIR</b></dt> 
<dd>Realtime metadata file subdirectory.</dd> 
<dt><b>XFS_SCRUB_METAPATH_RTBITMAP</b></dt> 
<dd>Realtime bitmap file.</dd> 
<dt><b>XFS_SCRUB_METAPATH_RTSUMMARY</b></dt> 
<dd>Realtime summary file.</dd> 
<dt><b>XFS_SCRUB_METAPATH_QUOTADIR</b></dt> 
<dd>Quota metadata file subdirectory.</dd> 
<dt><b>XFS_SCRUB_METAPATH_USRQUOTA</b></dt> 
<dd>User quota file.</dd> 
<dt><b>XFS_SCRUB_METAPATH_GRPQUOTA</b></dt> 
<dd>Group quota file.</dd> 
<dt><b>XFS_SCRUB_METAPATH_PRJQUOTA</b></dt> 
<dd>Project quota file.</dd> 
<dt><b>XFS_SCRUB_METAPATH_RTRMAPBT</b></dt> 
<dd>Realtime rmap btree file.</dd> 
<dt><b>XFS_SCRUB_METAPATH_RTREFCOUNTBT</b></dt> 
<dd>Realtime reference count btree file.</dd>
</dl> <p>The values of <i>sm_agno</i> and <i>sm_gen</i> must be zero.</p> 
<p>The field <i>sm_flags</i> control the behavior of the scrub operation and provide more information about the outcome of the operation. If none of the <b>XFS_SCRUB_OFLAG_*</b> flags are set upon return, the metadata is clean.</p> <dl> 
<dt><b>XFS_SCRUB_IFLAG_REPAIR</b></dt> 
<dd>If the caller sets this flag, the kernel driver will examine the metadata and try to fix all problems and to optimize metadata when possible. If no errors occur during the repair operation, the check is performed a second time to determine whether the repair succeeded. If errors occur, the call returns an error status immediately.</dd> 
<dt><b>XFS_SCRUB_OFLAG_CORRUPT</b></dt> 
<dd>The metadata was corrupt when the call returned. If <b>XFS_SCRUB_IFLAG_REPAIR</b> was specified, then an attempted repair failed to fix the problem. Unmount the filesystem and run <b>xfs_repair</b> to fix the filesystem.</dd> 
<dt><b>XFS_SCRUB_OFLAG_PREEN</b></dt> 
<dd>The metadata is ok, but some aspect of the metadata could be optimized to increase performance. Call again with <b>XFS_SCRUB_IFLAG_REPAIR</b> to optimize the metadata.</dd> 
<dt><b>XFS_SCRUB_OFLAG_XFAIL</b></dt> 
<dd>Filesystem errors were encountered when accessing other metadata to cross-reference the records attached to this metadata object.</dd> 
<dt><b>XFS_SCRUB_OFLAG_XCORRUPT</b></dt> 
<dd>Discrepancies were found when cross-referencing the records attached to this metadata object against all other available metadata in the system.</dd> 
<dt><b>XFS_SCRUB_OFLAG_INCOMPLETE</b></dt> 
<dd>The checker was unable to complete its check of all records.</dd> 
<dt><b>XFS_SCRUB_OFLAG_WARNING</b></dt> 
<dd>The checker encountered a metadata object with potentially problematic records. However, the records were not obviously corrupt.</dd>
</dl> <p>For metadata checkers that operate on inodes or inode metadata, the fields <i>sm_ino</i> and <i>sm_gen</i> are the inode number and generation number of the inode to check. If the inode number is zero, the inode represented by <i>dest_fd</i> is used instead. If the generation number of the inode does not match <i>sm_gen</i>, the call will return an error code for the invalid argument. The <i>sm_agno</i> field must be zero.</p>
<p>For metadata checkers that operate on allocation group metadata, the field <i>sm_agno</i> indicates the allocation group in which to find the metadata. The <i>sm_ino</i> and <i>sm_gen</i> fields must be zero.</p>
<p>For metadata checkers that operate on filesystem-wide metadata, no further arguments are required. <i>sm_agno</i>, <i>sm_ino</i>, and <i>sm_gen</i> must all be zero.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The filesystem object is busy; the operation will have to be tried again.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Severe filesystem corruption was detected and could not be repaired. Unmount the filesystem and run <b>xfs_repair</b> to fix the filesystem.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of the arguments specified is invalid.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified metadata object does not exist. For example, this error code is returned for a <b>XFS_SCRUB_TYPE_REFCNTBT</b> request on a filesystem that does not support reflink.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was not sufficient memory to perform the scrub or repair operation. Some operations (most notably reference count checking) require large amounts of memory.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is not enough free disk space to attempt a repair.</dd> 
<dt><b>ENOTRECOVERABLE</b></dt> 
<dd>Filesystem was mounted in <b>norecovery</b> mode and therefore has an unclean log. Neither scrub nor repair operations can be attempted with an unclean log.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>Online scrubbing or repair were not enabled.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Repairs of the requested metadata object are not supported.</dd> 
<dt><b>EROFS</b></dt> 
<dd>Filesystem is read-only and a repair was requested.</dd> 
<dt><b>ESHUTDOWN</b></dt> 
<dd>Filesystem is shut down due to previous errors.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>NOTES</h2>
<p>These operations may block other filesystem operations for a long time. A calling process can stop the operation by being sent a fatal signal, but non-fatal signals are blocked.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) <b><a href="/docs/linux/man/8-xfs_scrub/">xfs_scrub</a></b>(8) <b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8)</p>
