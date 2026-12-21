---

title: "statx(2)"
name: "statx"
section: "2"
letter: "s"
url: "/docs/linux/man/2-statx/"
description: "statx – get file status (extended)"
---

<p>statx – get file status (extended)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE          /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int statx(int dirfd, const char *_Nullable restrict path,
          int flags, unsigned int mask,
          struct statx *restrict statxbuf);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns information about a file, storing it in the buffer pointed to by <i>statxbuf</i>. The returned buffer is a structure of the following type:</p>

<pre>struct statx {
    __u32 stx_mask;        /* Mask of bits indicating
                              filled fields */
    __u32 stx_blksize;     /* Block size for filesystem I/O */
    __u64 stx_attributes;  /* Extra file attribute indicators */
    __u32 stx_nlink;       /* Number of hard links */
    __u32 stx_uid;         /* User ID of owner */
    __u32 stx_gid;         /* Group ID of owner */
    __u16 stx_mode;        /* File type and mode */
    __u64 stx_ino;         /* Inode number */
    __u64 stx_size;        /* Total size in bytes */
    __u64 stx_blocks;      /* Number of 512B blocks allocated */
    __u64 stx_attributes_mask;
                           /* Mask to show what's supported
                              in stx_attributes */
    /* The following fields are file timestamps */
    struct statx_timestamp stx_atime;  /* Last access */
    struct statx_timestamp stx_btime;  /* Creation */
    struct statx_timestamp stx_ctime;  /* Last status change */
    struct statx_timestamp stx_mtime;  /* Last modification */
    /* If this file represents a device, then the next two
       fields contain the ID of the device */
    __u32 stx_rdev_major;  /* Major ID */
    __u32 stx_rdev_minor;  /* Minor ID */
    /* The next two fields contain the ID of the device
       containing the filesystem where the file resides */
    __u32 stx_dev_major;   /* Major ID */
    __u32 stx_dev_minor;   /* Minor ID */
    __u64 stx_mnt_id;      /* Mount ID */
    /* Direct I/O alignment restrictions */
    __u32 stx_dio_mem_align;
    __u32 stx_dio_offset_align;
    __u64 stx_subvol;      /* Subvolume identifier */
    /* Direct I/O atomic write limits */
    __u32 stx_atomic_write_unit_min;
    __u32 stx_atomic_write_unit_max;
    __u32 stx_atomic_write_segments_max;
    /* File offset alignment for direct I/O reads */
    __u32 stx_dio_read_offset_align;
    /* Direct I/O atomic write max opt limit */
    __u32 stx_atomic_write_unit_max_opt;
};
</pre><p>The file timestamps are structures of the following type:</p>

<pre>struct statx_timestamp {
    __s64 tv_sec;    /* Seconds since the Epoch (UNIX time) */
    __u32 tv_nsec;   /* Nanoseconds since tv_sec */
};
</pre><p>(Note that reserved space and padding is omitted.)</p> <h3>Invoking statx():</h3>
<p>To access a file's status, no permissions are required on the file itself, but in the case of <b>statx</b>() with a pathname, execute (search) permission is required on all of the directories in <i>path</i> that lead to the file.</p>
<p><b>statx</b>() uses <i>path</i>, <i>dirfd</i>, and <i>flags</i> to identify the target file in one of the following ways:</p>
<dl> 
<dt>An absolute pathname</dt> 
<dd>If <i>path</i> begins with a slash, then it is an absolute pathname that identifies the target file. In this case, <i>dirfd</i> is ignored.</dd> 
<dt>A relative pathname</dt> 
<dd>If <i>path</i> is a string that begins with a character other than a slash and <i>dirfd</i> is <b>AT_FDCWD</b>, then <i>path</i> is a relative pathname that is interpreted relative to the process's current working directory.</dd> 
<dt>A directory-relative pathname</dt> 
<dd>If <i>path</i> is a string that begins with a character other than a slash and <i>dirfd</i> is a file descriptor that refers to a directory, then <i>path</i> is a relative pathname that is interpreted relative to the directory referred to by <i>dirfd</i>. (See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why this is useful.)</dd> 
<dt>By file descriptor</dt> 
<dd>If <i>path</i> is an empty string (or NULL since Linux 6.11) and the <b>AT_EMPTY_PATH</b> flag is specified in <i>flags</i> (see below), then the target file is the one referred to by the file descriptor <i>dirfd</i>.</dd>
</dl>
<p><i>flags</i> can be used to influence a pathname-based lookup. A value for <i>flags</i> is constructed by ORing together zero or more of the following constants:</p>
<dl> 
<dt><b>AT_EMPTY_PATH</b></dt> 
<dd>If <i>path</i> is an empty string (or NULL since Linux 6.11), operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag). In this case, <i>dirfd</i> can refer to any type of file, not just a directory.</dd>
<dd>If <i>dirfd</i> is <b>AT_FDCWD</b>, the call operates on the current working directory.</dd></dl>
<dl> 
<dt><b>AT_NO_AUTOMOUNT</b></dt> 
<dd>Don't automount the terminal (&quot;basename&quot;) component of <i>path</i> if it is a directory that is an automount point. This allows the caller to gather attributes of an automount point (rather than the location it would mount). This flag has no effect if the mount point has already been mounted over.</dd>
<dd>The <b>AT_NO_AUTOMOUNT</b> flag can be used in tools that scan directories to prevent mass-automounting of a directory of automount points.</dd> 
 
<dd>All of <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), and <b><a href="/docs/linux/man/2-fstatat/">fstatat</a></b>(2) act as though <b>AT_NO_AUTOMOUNT</b> was set.</dd></dl>
<dl> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If <i>path</i> is a symbolic link, do not dereference it: instead return information about the link itself, like <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2).</dd>
</dl>
<p><i>flags</i> can also be used to control what sort of synchronization the kernel will do when querying a file on a remote filesystem. This is done by ORing in one of the following values:</p>
<dl> 
<dt><b>AT_STATX_SYNC_AS_STAT</b></dt> 
<dd>Do whatever <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) does. This is the default and is very much filesystem-specific.</dd> 
<dt><b>AT_STATX_FORCE_SYNC</b></dt> 
<dd>Force the attributes to be synchronized with the server. This may require that a network filesystem perform a data writeback to get the timestamps correct.</dd> 
<dt><b>AT_STATX_DONT_SYNC</b></dt> 
<dd>Don't synchronize anything, but rather just take whatever the system has cached if possible. This may mean that the information returned is approximate, but, on a network filesystem, it may not involve a round trip to the server - even if no lease is held.</dd>
</dl>
<p>The <i>mask</i> argument to <b>statx</b>() is used to tell the kernel which fields the caller is interested in. <i>mask</i> is an ORed combination of the following constants:</p>

<table> <tr> <td><b>STATX_TYPE</b></td> <td>Want stx_mode &amp; S_IFMT</td> </tr> <tr> <td><b>STATX_MODE</b></td> <td>Want stx_mode &amp; ~S_IFMT</td> </tr> <tr> <td><b>STATX_NLINK</b></td> <td>Want stx_nlink</td> </tr> <tr> <td><b>STATX_UID</b></td> <td>Want stx_uid</td> </tr> <tr> <td><b>STATX_GID</b></td> <td>Want stx_gid</td> </tr> <tr> <td><b>STATX_ATIME</b></td> <td>Want stx_atime</td> </tr> <tr> <td><b>STATX_MTIME</b></td> <td>Want stx_mtime</td> </tr> <tr> <td><b>STATX_CTIME</b></td> <td>Want stx_ctime</td> </tr> <tr> <td><b>STATX_INO</b></td> <td>Want stx_ino</td> </tr> <tr> <td><b>STATX_SIZE</b></td> <td>Want stx_size</td> </tr> <tr> <td><b>STATX_BLOCKS</b></td> <td>Want stx_blocks</td> </tr> <tr> <td><b>STATX_BASIC_STATS</b></td> <td>[All of the above]</td> </tr> <tr> <td><b>STATX_BTIME</b></td> <td>Want stx_btime</td> </tr> <tr> <td><b>STATX_ALL</b></td> <td>The same as STATX_BASIC_STATS | STATX_BTIME.</td> </tr> <tr> <td><b></b></td> <td>It is deprecated and should not be used.</td> </tr> <tr> <td><b>STATX_MNT_ID</b></td> <td>Want stx_mnt_id (since Linux 5.8)</td> </tr> <tr> <td><b>STATX_DIOALIGN</b></td> <td>Want stx_dio_mem_align and stx_dio_offset_align.</td> </tr> <tr> <td><b></b></td> <td>(since Linux 6.1; support varies by filesystem)</td> </tr> <tr> <td><b>STATX_MNT_ID_UNIQUE</b></td> <td>Want unique stx_mnt_id (since Linux 6.8)</td> </tr> <tr> <td><b>STATX_SUBVOL</b></td> <td>Want stx_subvol</td> </tr> <tr> <td><b></b></td> <td>(since Linux 6.10; support varies by filesystem)</td> </tr> <tr> <td><b>STATX_WRITE_ATOMIC</b></td> <td>Want stx_atomic_write_unit_min,</td> </tr> <tr> <td><b></b></td> <td>stx_atomic_write_unit_max,</td> </tr> <tr> <td><b></b></td> <td>stx_atomic_write_segments_max,</td> </tr> <tr> <td><b></b></td> <td>and stx_atomic_write_unit_max_opt.</td> </tr> <tr> <td><b></b></td> <td>(since Linux 6.11; support varies by filesystem)</td> </tr> <tr> <td><b>STATX_DIO_READ_ALIGN</b></td> <td>Want stx_dio_read_offset_align.</td> </tr> <tr> <td><b></b></td> <td>(since Linux 6.14; support varies by filesystem)</td> </tr>
</table><p>Note that, in general, the kernel does <i>not</i> reject values in <i>mask</i> other than the above. (For an exception, see <b>EINVAL</b> in errors.) Instead, it simply informs the caller which values are supported by this kernel and filesystem via the <i>statx.stx_mask</i> field. Therefore, <i>do not</i> simply set <i>mask</i> to <b>UINT_MAX</b> (all bits set), as one or more bits may, in the future, be used to specify an extension to the buffer.</p> <h3>The returned information</h3>
<p>The status information for the target file is returned in the <i>statx</i> structure pointed to by <i>statxbuf</i>. Included in this is <i>stx_mask</i> which indicates what other information has been returned. <i>stx_mask</i> has the same format as the <i>mask</i> argument and bits are set in it to indicate which fields have been filled in.</p>
<p>It should be noted that the kernel may return fields that weren't requested and may fail to return fields that were requested, depending on what the backing filesystem supports. (Fields that are given values despite being unrequested can just be ignored.) In either case, <i>stx_mask</i> will not be equal <i>mask</i>.</p>
<p>If a filesystem does not support a field or if it has an unrepresentable value (for instance, a file with an exotic type), then the mask bit corresponding to that field will be cleared in <i>stx_mask</i> even if the user asked for it and a dummy value will be filled in for compatibility purposes if one is available (e.g., a dummy UID and GID may be specified to mount under some circumstances).</p>
<p>A filesystem may also fill in fields that the caller didn't ask for if it has values for them available and the information is available at no extra cost. If this happens, the corresponding bits will be set in <i>stx_mask</i>.</p>
<p><i>Note</i>: for performance and simplicity reasons, different fields in the <i>statx</i> structure may contain state information from different moments during the execution of the system call. For example, if <i>stx_mode</i> or <i>stx_uid</i> is changed by another process by calling <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2) or <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b>stat</b>() might return the old <i>stx_mode</i> together with the new <i>stx_uid</i>, or the old <i>stx_uid</i> together with the new <i>stx_mode</i>.</p>
<p>Apart from <i>stx_mask</i> (which is described above), the fields in the <i>statx</i> structure are:</p>
<dl> 
<dt><i>stx_blksize</i></dt> 
<dd>The &quot;preferred&quot; block size for efficient filesystem I/O. (Writing to a file in smaller chunks may cause an inefficient read-modify-rewrite.)</dd> 
<dt><i>stx_attributes</i></dt> 
<dd>Further status information about the file (see below for more information).</dd> 
<dt><i>stx_nlink</i></dt> 
<dd>The number of hard links on a file.</dd> 
<dt><i>stx_uid</i></dt> 
<dd>This field contains the user ID of the owner of the file.</dd> 
<dt><i>stx_gid</i></dt> 
<dd>This field contains the ID of the group owner of the file.</dd> 
<dt><i>stx_mode</i></dt> 
<dd>The file type and mode. See <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7) for details.</dd> 
<dt><i>stx_ino</i></dt> 
<dd>The inode number of the file.</dd> 
<dt><i>stx_size</i></dt> 
<dd>The size of the file (if it is a regular file or a symbolic link) in bytes. The size of a symbolic link is the length of the pathname it contains, without a terminating null byte.</dd> 
<dt><i>stx_blocks</i></dt> 
<dd>The number of blocks allocated to the file on the medium, in 512-byte units. (This may be smaller than <i>stx_size</i>/512 when the file has holes.)</dd> 
<dt><i>stx_attributes_mask</i></dt> 
<dd>A mask indicating which bits in <i>stx_attributes</i> are supported by the VFS and the filesystem.</dd> 
<dt><i>stx_atime</i></dt> 
<dd>The file's last access timestamp.</dd> 
<dt><i>stx_btime</i></dt> 
<dd>The file's creation timestamp.</dd> 
<dt><i>stx_ctime</i></dt> 
<dd>The file's last status change timestamp.</dd> 
<dt><i>stx_mtime</i></dt> 
<dd>The file's last modification timestamp.</dd> 
<dt><i>stx_dev_major</i></dt> 
 
<dt><i>stx_dev_minor</i></dt> 
<dd>The device on which this file (inode) resides.</dd> 
<dt><i>stx_rdev_major</i></dt> 
 
<dt><i>stx_rdev_minor</i></dt> 
<dd>The device that this file (inode) represents if the file is of block or character device type.</dd> 
<dt><i>stx_mnt_id</i></dt> 
<dd>If using STATX_MNT_ID, this is the mount ID of the mount containing the file. This is the same number reported by <b><a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a></b>(2) and corresponds to the number in the first field in one of the records in <i>/proc/self/mountinfo</i>.</dd>
<dd>If using STATX_MNT_ID_UNIQUE, this is the unique mount ID of the mount containing the file. This is the number reported by <b>listmount</b>(2) and is the ID used to query the mount with <b>statmount</b>(2)<b>.</b> It is guaranteed to not be reused while the system is running.</dd></dl>
<dl> 
<dt><i>stx_dio_mem_align</i></dt> 
<dd>The alignment (in bytes) required for user memory buffers for direct I/O (<b>O_DIRECT</b>) on this file, or 0 if direct I/O is not supported on this file.</dd>
<dd><b>STATX_DIOALIGN</b> (<i>stx_dio_mem_align</i> and <i>stx_dio_offset_align</i>) is supported on block devices since Linux 6.1. The support on regular files varies by filesystem; it is supported by ext4, f2fs, and xfs since Linux 6.1.</dd></dl>
<dl> 
<dt><i>stx_dio_offset_align</i></dt> 
<dd>The alignment (in bytes) required for file offsets and I/O segment lengths for direct I/O (<b>O_DIRECT</b>) on this file, or 0 if direct I/O is not supported on this file. This will only be nonzero if <i>stx_dio_mem_align</i> is nonzero, and vice versa.</dd> 
<dt><i>stx_dio_read_offset_align</i></dt> 
<dd>The alignment (in bytes) required for file offsets and I/O segment lengths for direct I/O reads (<b>O_DIRECT</b>) on this file. If zero, the limit in <i>stx_dio_offset_align</i> applies for reads as well. If non-zero, this value must be smaller than or equal to <i>stx_dio_offset_align</i> which must be provided by the file system if requested by the application. The memory alignment in <i>stx_dio_mem_align</i> is not affected by this value.</dd>
<dd><b>STATX_DIO_READ_ALIGN</b> (<i>stx_dio_offset_align</i>) is supported by xfs on regular files since Linux 6.14.</dd></dl>
<dl> 
<dt><i>stx_subvol</i></dt> 
<dd>Subvolume number of the current file.</dd>
<dd>Subvolumes are fancy directories, i.e., they form a tree structure that may be walked recursively. Support varies by filesystem; it is supported by bcachefs and btrfs since Linux 6.10.</dd></dl>
<dl> 
<dt><i>stx_atomic_write_unit_min</i></dt> 
 
<dt><i>stx_atomic_write_unit_max</i></dt> 
<dd>The minimum and maximum sizes (in bytes) supported for direct I/O (<b>O_DIRECT</b>) on the file to be written with torn-write protection. These values are each guaranteed to be a power-of-2.</dd>
<dd><b>STATX_WRITE_ATOMIC</b> (<i>stx_atomic_write_unit_min</i>, <i>stx_atomic_write_unit_max</i>, and <i>stx_atomic_write_segments_max</i>) is supported on block devices since Linux 6.11. The support on regular files varies by filesystem; it is supported by xfs and ext4 since Linux 6.13.</dd></dl>
<dl> 
<dt><i>stx_atomic_write_unit_max_opt</i></dt> 
<dd>The maximum size (in bytes) which is optimised for writes issued with torn-write protection. If non-zero, this value will not exceed the value in <i>stx_atomic_write_unit_max</i> and will not be less than the value in <i>stx_atomic_write_unit_min</i>. A value of zero indicates that <i>stx_atomic_write_unit_max</i> is the optimised limit. Slower writes may be experienced when the size of the write exceeds <i>stx_atomic_write_unit_max_opt</i> (when non-zero).</dd> 
<dt><i>stx_atomic_write_segments_max</i></dt> 
<dd>The maximum number of elements in an array of vectors for a write with torn-write protection enabled. See <b>RWF_ATOMIC</b> flag for <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2).</dd>
</dl>
<p>For further information on the above fields, see <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7).</p> <h3>File attributes</h3>
<p>The <i>stx_attributes</i> field contains a set of ORed flags that indicate additional attributes of the file. Note that any attribute that is not indicated as supported by <i>stx_attributes_mask</i> has no usable value here. The bits in <i>stx_attributes_mask</i> correspond bit-by-bit to <i>stx_attributes</i>.</p>
<p>The flags are as follows:</p>
<dl> 
<dt><b>STATX_ATTR_COMPRESSED</b></dt> 
<dd>The file is compressed by the filesystem and may take extra resources to access.</dd> 
<dt><b>STATX_ATTR_IMMUTABLE</b></dt> 
<dd>The file cannot be modified: it cannot be deleted or renamed, no hard links can be created to this file and no data can be written to it. See <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1).</dd> 
<dt><b>STATX_ATTR_APPEND</b></dt> 
<dd>The file can only be opened in append mode for writing. Random access writing is not permitted. See <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1).</dd> 
<dt><b>STATX_ATTR_NODUMP</b></dt> 
<dd>File is not a candidate for backup when a backup program such as <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8) is run. See <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1).</dd> 
<dt><b>STATX_ATTR_ENCRYPTED</b></dt> 
<dd>A key is required for the file to be encrypted by the filesystem.</dd> 
<dt><b>STATX_ATTR_VERITY</b> (since Linux 5.5)</dt> 
<dd>The file has fs-verity enabled. It cannot be written to, and all reads from it will be verified against a cryptographic hash that covers the entire file (e.g., via a Merkle tree).</dd> 
<dt><b>STATX_ATTR_WRITE_ATOMIC</b> (since Linux 6.11)</dt> 
<dd>The file supports torn-write protection.</dd> 
<dt><b>STATX_ATTR_DAX</b> (since Linux 5.8)</dt> 
<dd>The file is in the DAX (cpu direct access) state. DAX state attempts to minimize software cache effects for both I/O and memory mappings of this file. It requires a file system which has been configured to support DAX.</dd>
<dd>DAX generally assumes all accesses are via CPU load / store instructions which can minimize overhead for small accesses, but may adversely affect CPU utilization for large transfers.</dd> 
 
<dd>File I/O is done directly to/from user-space buffers and memory mapped I/O may be performed with direct memory mappings that bypass the kernel page cache.</dd> 
 
<dd>While the DAX property tends to result in data being transferred synchronously, it does not give the same guarantees as the <b>O_SYNC</b> flag (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)), where data and the necessary metadata are transferred together.</dd> 
 
<dd>A DAX file may support being mapped with the <b>MAP_SYNC</b> flag, which enables a program to use CPU cache flush instructions to persist CPU store operations without an explicit <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2). See <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) for more information.</dd></dl>
<dl> 
<dt><b>STATX_ATTR_MOUNT_ROOT</b> (since Linux 5.8)</dt> 
<dd>The file is the root of a mount.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for one of the directories in the path prefix of <i>path</i>. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> or <i>statxbuf</i> points to a location outside the process's accessible address space or is NULL (except since Linux 6.11 if <b>AT_EMPTY_PATH</b> is specified in <i>flags</i>, <i>path</i> is allowed to be NULL).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Reserved flag specified in <i>mask</i>. (Currently, there is one such flag, designated by the constant <b>STATX__RESERVED</b>, with the value 0x80000000U.)</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links encountered while traversing the pathname.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not exist, or <i>path</i> is an empty string and <b>AT_EMPTY_PATH</b> was not specified in <i>flags</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory (i.e., kernel memory).</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of <i>path</i> is not a directory or <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.11, glibc 2.28.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b><a href="/docs/linux/man/1-stat/">stat</a></b>(1), <b><a href="/docs/linux/man/2-access/">access</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a></b>(2), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
