---
title: "listmount(2)"
name: "listmount"
section: "2"
letter: "l"
url: "/docs/linux/man/2-listmount/"
description: "listmount – get a list of mount ID's"
---

<p>listmount – get a list of mount ID's</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/mount.h&gt;  /* Definition of struct mnt_id_req constants */
#include &lt;unistd.h&gt;
int syscall(size_t n;
            SYS_listmount, struct mnt_id_req *req,
            uint64_t mnt_ids[n], size_t n,
            unsigned long flags);
#include &lt;linux/mount.h&gt;
struct mnt_id_req {
    __u32  size;    /* sizeof(struct mnt_id_req) */
    __u64  mnt_id;  /* The parent mnt_id being searched */
    __u64  param;   /* The next mnt_id we want to find */
};</code></pre><p>Note: glibc provides no wrapper for listmount(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>To access the mounts in your namespace, you must have CAP_SYS_ADMIN in the user namespace.</p>
<p>This function returns a list of mount IDs under the <b>req.mnt_id</b>. This is meant to be used in conjuction with <b><a href="/docs/linux/man/2-statmount/">statmount</a></b>(2) in order to provide a way to iterate and discover mounted file systems.</p> <h3>The mnt_id_req structure</h3>
<p><i>req.size</i> is used by the kernel to determine which struct <i>mnt_id_req</i> is being passed in, it should always be set to <i>sizeof(struct mnt_id_req)</i>.</p>
<p><i>req.mnt_id</i> is the parent mnt_id that we will list from, which can either be <b>LSMT_ROOT</b> which means the root mount of the current mount namespace, or a mount ID obtained from either <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) using <b>STATX_MNT_ID_UNIQUE</b> or from <b><a href="/docs/linux/man/2-listmount/">listmount</a></b>(2)<b>.</b></p>
<p><i>req.param</i> is used to tell the kernel what mount ID to start the list from. This is useful if multiple calls to <b><a href="/docs/linux/man/2-listmount/">listmount</a></b>(2) are required. This can be set to the last mount ID returned in order to resume from a previous spot in the list.</p> <h2>RETURN VALUE</h2>
<p>On success, the number of entries filled into <i>mnt_ids</i> is returned; 0 if there are no more mounts left. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have <b>CAP_SYS_ADMIN</b> in the user namespace.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>req</i> or <i>mnt_ids</i> points to a location outside the process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>req</i> is of insufficient size to be utilized.</dd> 
<dt><b>E2BIG</b></dt> 
<dd><i>req</i> is too large, the limit is the architectures page size.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified <i>req.mnt_id</i> doesn't exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory (i.e., kernel memory).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-statmount/">statmount</a></b>(2), <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2)</p>
