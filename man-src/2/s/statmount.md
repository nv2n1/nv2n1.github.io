---
title: "statmount(2)"
name: "statmount"
section: "2"
letter: "s"
url: "/docs/linux/man/2-statmount/"
description: "statmount – get a mount status"
---

<p>statmount – get a mount status</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/mount.h&gt;  /* Definition of STATMOUNT_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_statmount, struct mnt_id_req *req,
            struct statmount *smbuf, size_t bufsize,
            unsigned int flags);
#include &lt;linux/mount.h&gt;
struct mnt_id_req {
    __u32  size;        /* sizeof(struct mnt_id_req) */
    union {
        __u32  mnt_ns_fd;  /* fd of mnt_ns to query the mnt_id in */
        __u32  mnt_fd;     /* fd on the mount being queried */
    };
    __u64  mnt_id;      /* The mnt_id being queried */
    __u64  param;       /* ORed combination of the STATMOUNT_ constants */
    __u32  mnt_ns_id;   /* The id of mnt_ns to query the mnt_id in */
};
struct statmount {
    __u32  size;
    __u32  mnt_opts;
    __u64  mask;
    __u32  sb_dev_major;
    __u32  sb_dev_minor;
    __u64  sb_magic;
    __u32  sb_flags;
    __u32  fs_type;
    __u64  mnt_id;
    __u64  mnt_parent_id;
    __u32  mnt_id_old;
    __u32  mnt_parent_id_old;
    __u64  mnt_attr;
    __u64  mnt_propagation;
    __u64  mnt_peer_group;
    __u64  mnt_master;
    __u64  propagate_from;
    __u32  mnt_root;
    __u32  mnt_point;
    __u64  mnt_ns_id;
    __u32  fs_subtype;
    __u32  sb_source;
    __u32  opt_num;
    __u32  opt_array;
    __u32  opt_sec_num;
    __u32  opt_sec_array;
    __u32  mnt_uidmap_num;
    __u32  mnt_uidmap;
    __u32  mnt_gidmap_num;
    __u32  mnt_gidmap;
    __u64  supported_mask;
    char   str[];
};</code></pre><p>Note: glibc provides no wrapper for statmount(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>To access a mount's status, the caller must have CAP_SYS_ADMIN in the user namespace. In case of accessing a mount in a foreign mount namespace (specified via <i>req.mnt_ns_id</i> or <i>req.mnt_ns_fd</i>), the foreign mount namespace should be child of the current namespace.</p>
<p>This function returns information about a mount, storing it in the buffer pointed to by <i>smbuf</i>. The returned buffer is a <i>struct statmount</i> which is of size <i>bufsize</i> with the fields filled in as described below. <i>flags</i> must either be 0 or <b>STATMOUNT_BY_FD</b>.</p>
<p>(Note that reserved space and padding is omitted.)</p> <h3>The mnt_id_req structure</h3>
<p><i>req.size</i> is used by the kernel to determine which <i>struct mnt_id_req</i> is being passed in; it should always be set to <i>sizeof(struct mnt_id_req)</i>.</p>
<p><i>req.mnt_ns_fd</i> can be obtained from <b>PIDFD_GET_MNT_NAMESPACE</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation or by opening a file descriptor to <i>/proc/</i>pid<i>/ns/mnt</i> and is used to specify a foreign mount namespace in which to query <i>req.mnt_id</i> (since Linux 6.18).</p>
<p><i>req.mnt_fd</i> is a file descriptor on a mount. If <b>STATMOUNT_BY_FD</b> flag is specified, <i>req.mnt_id</i> and <i>req.mnt_ns_id</i> are zeroed, the function will return information about the mount the file descriptor is on (since Linux 7.0).</p>
<p>The fd can also be on a mount that has been lazily unmounted (see <b><a href="/docs/linux/man/2-umount2/">umount2</a></b>(2) with <b>MNT_DETACH</b>). In this case, <b>STATMOUNT_MNT_POINT</b> and <b>STATMOUNT_MNT_NS_ID</b> will be unset, since an unmounted mount is no longer a part of the filesystem.</p>
<p><i>req.mnt_id</i> can be obtained from either <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) using <b>STATX_MNT_ID_UNIQUE</b> or from <b><a href="/docs/linux/man/2-listmount/">listmount</a></b>(2) and is used as the identifier to query the status of the desired mount point.</p>
<p><i>req.param</i> is used to tell the kernel which fields the caller is interested in. It is an ORed combination of the following constants</p>

<table> <tr> <td><b>STATMOUNT_SB_BASIC</b></td> <td>/* Want/got sb_* */</td> </tr> <tr> <td><b>STATMOUNT_MNT_BASIC</b></td> <td>/* Want/got mnt_* */</td> </tr> <tr> <td><b>STATMOUNT_PROPAGATE_FROM</b></td> <td>/* Want/got propagate_from */</td> </tr> <tr> <td><b>STATMOUNT_MNT_ROOT</b></td> <td>/* Want/got mnt_root */</td> </tr> <tr> <td><b>STATMOUNT_MNT_POINT</b></td> <td>/* Want/got mnt_point */</td> </tr> <tr> <td><b>STATMOUNT_FS_TYPE</b></td> <td>/* Want/got fs_type */</td> </tr> <tr> <td><b>STATMOUNT_MNT_NS_ID</b></td> <td>/* Want/got mnt_ns_id */</td> </tr> <tr> <td><b>STATMOUNT_MNT_OPTS</b></td> <td>/* Want/got mnt_opts */</td> </tr> <tr> <td><b>STATMOUNT_FS_SUBTYPE</b></td> <td>/* Want/got fs_subtype */</td> </tr> <tr> <td><b>STATMOUNT_SB_SOURCE</b></td> <td>/* Want/got sb_source */</td> </tr> <tr> <td><b>STATMOUNT_OPT_ARRAY</b></td> <td>/* Want/got opt_{num,array} */</td> </tr> <tr> <td><b>STATMOUNT_OPT_SEC_ARRAY</b></td> <td>/* Want/got opt_sec_{num,array} */</td> </tr> <tr> <td><b>STATMOUNT_MNT_UIDMAP</b></td> <td>/* Want/got uidmap{_num,} */</td> </tr> <tr> <td><b>STATMOUNT_MNT_GIDMAP</b></td> <td>/* Want/got gidmap{_num,} */</td> </tr> <tr> <td><b>STATMOUNT_SUPPORTED_MASK</b></td> <td>/* Want/got supported mask flags */</td> </tr>
</table><p>In general, the kernel does <i>not</i> reject values in <i>req.param</i> other than the above. (For an exception, see <b>EINVAL</b> in errors.) Instead, it simply informs the caller which values are supported by this kernel and filesystem via the <i>statmount.mask</i> field. Therefore, <i>do not</i> simply set <i>req.param</i> to <b>UINT_MAX</b> (all bits set), as one or more bits may, in the future, be used to specify an extension to the buffer.</p>
<p><i>req.mnt_ns_id</i> can be obtained from <b>NS_GET_MNTNS_ID</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation and is used to specify a foreign mount namespace in which to query <i>req.mnt_id</i> (since Linux 6.11).</p> <h3>The returned information</h3>
<p>The status information for the target mount is returned in the <i>statmount</i> structure pointed to by <i>smbuf</i>.</p>
<p>The fields in the <i>statmount</i> structure are:</p>
<dl> 
<dt><i>smbuf.size</i></dt> 
<dd>The size of the returned <i>smbuf</i> structure, including any of the strings fields that were filled.</dd> 
<dt><i>smbuf.mnt_opts</i> (since Linux 6.11)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains a comma separated list of mount options, similiar to those in <b>proc_pid_mountinfo</b>(5)<b>.</b> It is a null-terminated string.</dd> 
<dt><i>smbuf.mask</i></dt> 
<dd>The ORed combination of <b>STATMOUNT_</b><i>*</i> flags indicating which fields were filled in and thus valid. The kernel may return fields that weren't requested, and may fail to return fields that were requested, depending on what the backing file system and kernel supports. In either case, <i>req.param</i> will not be equal to <i>mask</i>.</dd> 
<dt><i>smbuf.sb_dev_major</i></dt> 
 
<dt><i>smbuf.sb_dev_minor</i></dt> 
<dd>The device that is mounted at this mount point.</dd> 
<dt><i>smbuf.sb_magic</i></dt> 
<dd>The file system specific super block magic.</dd> 
<dt><i>smbuf.sb_flags</i></dt> 
<dd>The flags that are set on the super block, an ORed combination of <b>SB_RDONLY</b>, <b>SB_SYNCHRONOUS</b>, <b>SB_DIRSYNC</b>, <b>SB_LAZYTIME</b>.</dd> 
<dt><i>smbuf.fs_type</i></dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains the string representation of the mounted file system. It is a null-terminated string.</dd> 
<dt><i>smbuf.mnt_id</i></dt> 
<dd>The unique mount ID of the mount.</dd> 
<dt><i>smbuf.mnt_parent_id</i></dt> 
<dd>The unique mount ID of the parent mount point of this mount. If this is the root mount point then <i>smbuf.mnt_id == smbuf.parent_mount_id</i>.</dd> 
<dt><i>smbuf.mnt_id_old</i></dt> 
<dd>This corresponds to the mount ID that is exported by <i>/proc/</i>pid<i>/mountinfo</i>.</dd> 
<dt><i>smbuf.mnt_parent_id_old</i></dt> 
<dd>This corresponds to the parent mount ID that is exported by <i>/proc/</i>pid<i>/mountinfo</i>.</dd> 
<dt><i>smbuf.mnt_attr</i></dt> 
<dd>The <b>MOUNT_ATTR_</b><i>*</i> flags set on this mount point.</dd> 
<dt><i>smbuf.mnt_propagation</i></dt> 
<dd>The mount propagation flags, which can be one of <b>MS_SHARED</b>, <b>MS_SLAVE</b>, <b>MS_PRIVATE</b>, <b>MS_UNBINDABLE</b>.</dd> 
<dt><i>smbuf.mnt_peer_group</i></dt> 
<dd>The ID of the shared peer group.</dd> 
<dt><i>smbuf.mnt_master</i></dt> 
<dd>The mount point receives its propagation from this mount ID.</dd> 
<dt><i>smbuf.propagate_from</i></dt> 
<dd>The ID from the namespace we propagated from.</dd> 
<dt><i>smbuf.mnt_root</i></dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains the string representation of the mount relative to the root of the file system. It is a null-terminated string.</dd> 
<dt><i>smbuf.mnt_point</i></dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains the string representation of the mount relative to the current root (ie if you are in a <b>chroot</b>). It is a null-terminated string.</dd> 
<dt><i>smbuf.mnt_ns_id</i> (since Linux 6.11)</dt> 
<dd>The unique ID of the mount namespace the mount belongs to.</dd> 
<dt><i>smbuf.fs_subtype</i> (since Linux 6.13)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains the string representation of the file system subtype. This is particularly useful for disambiguating FUSE mounts. It is a null-terminated string.</dd> 
<dt><i>smbuf.sb_source</i> (since Linux 6.13)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> that contains the source of the mount. It is a null-terminated string.</dd> 
<dt><i>smbuf.opt_num</i> (since Linux 6.13)</dt> 
<dd>The number of filesystem options set on the mount.</dd> 
<dt><i>smbuf.opt_array</i> (since Linux 6.13)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains file system options separated by null bytes. They can be iterated over with the help of <i>smbuf.opt_num</i>.</dd> 
<dt><i>smbuf.opt_sec_num</i> (since Linux 6.13)</dt> 
<dd>The number of security options set on the mount.</dd> 
<dt><i>smbuf.opt_sec_array</i> (since Linux 6.13)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains security options separated by null bytes. They can be iterated over with the help of <i>smbuf.opt_sec_num</i>.</dd> 
<dt><i>smbuf.mnt_uidmap_num</i> (since Linux 6.15)</dt> 
<dd>The number of uid mappings applied on the mount. If <i>smbuf.mask</i> has STATMOUNT_MNT_UIDMAP set and this field is 0, then uid mappings applied on the mount cannot be resolved in the user namespace of the caller.</dd> 
<dt><i>smbuf.mnt_uidmap</i> (since Linux 6.15)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains uid mappings as consecutive null-terminated strings. They can be iterated over with the help of <i>smbuf.mnt_uidmap_num</i>. The whole range of uid mappings must be resolvable in the user namespace of the caller.</dd> 
<dt><i>smbuf.mnt_gidmap_num</i> (since Linux 6.15)</dt> 
<dd>The number of gid mappings applied on the mount. If <i>smbuf.mask</i> has STATMOUNT_MNT_GIDMAP set and this field is 0, then gid mappings applied on the mount cannot be resolved in the user namespace of the caller.</dd> 
<dt><i>smbuf.mnt_gidmap</i> (since Linux 6.15)</dt> 
<dd>The offset to the location in the <i>smbuf.str</i> buffer that contains gid mappings as consecutive null-terminated strings. They can be iterated over with the help of <i>smbuf.mnt_gidmap_num</i>. The whole range of gid mappings must be resolvable in the user namespace of the caller.</dd> 
<dt><i>smbuf.supported_mask</i> (since Linux 6.15)</dt> 
<dd>The ORed combination of <b>STATMOUNT_</b><i>*</i> flags supported by the current kernel.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Permission is denied for accessing this mount.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>req</i> or <i>smbuf</i> points to a location outside the process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>req</i> is of insufficient size to be utilized.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Both <i>req.mnt_ns_id</i> and <i>req.mnt_ns_fd</i> were set.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>req.mnt_id</i> or <i>req.mnt_ns_id</i> was specified alongside <i>req.mnt_fd</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>req.mnt_fd</i> is an invalid file descriptor.</dd> 
<dt><b>E2BIG</b></dt> 
<dd><i>req</i> is too large.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The size of <i>smbuf</i> is too small to contain either the <i>smbuf.fs_type</i>, <i>smbuf.mnt_root</i>, or <i>smbuf.mnt_point</i>. Allocate a larger buffer and retry the call.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified <i>req.mnt_id</i> doesn't exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory (i.e., kernel memory).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-listmount/">listmount</a></b>(2), <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2)</p>
