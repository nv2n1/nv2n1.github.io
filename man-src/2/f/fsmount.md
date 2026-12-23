---
title: "fsmount(2)"
name: "fsmount"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fsmount/"
description: "fsmount – instantiate mount object from filesystem context"
---

<p>fsmount – instantiate mount object from filesystem context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mount.h&gt;
int fsmount(int fsfd, unsigned int flags, unsigned int attr_flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fsmount</b>() system call is part of the suite of file-descriptor-based mount facilities in Linux.</p>
<p><b>fsmount</b>() creates a new detached mount object for the root of the new filesystem instance referenced by the filesystem context file descriptor <i>fsfd</i>. A new file descriptor associated with the detached mount object is then returned. In order to create a mount object with <b>fsmount</b>(), the calling process must have the <b>CAP_SYS_ADMIN</b> capability.</p>
<p>The filesystem context must have been created with a call to <b><a href="/docs/linux/man/2-fsopen/">fsopen</a></b>(2) and then had a filesystem instance instantiated with a call to <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) with <b>FSCONFIG_CMD_CREATE</b> or <b>FSCONFIG_CMD_CREATE_EXCL</b> in order to be in the correct state for this operation (the &quot;awaiting-mount&quot; mode in kernel-developer parlance). Unlike <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2) with <b>OPEN_TREE_CLONE</b>, <b>fsmount</b>() can only be called once in the lifetime of a filesystem context to produce a mount object.</p>
<p>As with file descriptors returned from <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2) called with <b>OPEN_TREE_CLONE</b>, the returned file descriptor can then be used with <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), or other such system calls to do further mount operations. This mount object will be unmounted and destroyed when the file descriptor is closed if it was not otherwise attached to a mount point by calling <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2). (Note that the unmount operation on <b><a href="/docs/linux/man/2-close/">close</a></b>(2) is lazy—akin to calling <b><a href="/docs/linux/man/2-umount2/">umount2</a></b>(2) with <b>MNT_DETACH</b>; any existing open references to files from the mount object will continue to work, and the mount object will only be completely destroyed once it ceases to be busy.) The returned file descriptor also acts the same as one produced by <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with <b>O_PATH</b>, meaning it can also be used as a <i>dirfd</i> argument to &quot;*at()&quot; system calls.</p>
<p><i>flags</i> controls the creation of the returned file descriptor. A value for <i>flags</i> is constructed by bitwise ORing zero or more of the following constants:</p> <dl> 
<dt><b>FSMOUNT_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl> <p><i>attr_flags</i> specifies mount attributes which will be applied to the created mount object, in the form of <b>MOUNT_ATTR_</b><i>*</i> flags. The flags are interpreted as though <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2) was called with <i>attr.attr_set</i> set to the same value as <i>attr_flags</i>. <b>MOUNT_ATTR_</b><i>*</i> flags which would require specifying additional fields in <b><a href="/docs/linux/man/2-mount_attr/">mount_attr</a></b>(2type) (such as <b>MOUNT_ATTR_IDMAP</b>) are not valid flag values for <i>attr_flags</i>.</p>
<p>If the <b>fsmount</b>() operation is successful, the filesystem context associated with the file descriptor <i>fsfd</i> is reset and placed into reconfiguration mode, as if it were just returned by <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2). You may continue to use <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) with the now-reset filesystem context, including issuing the <b>FSCONFIG_CMD_RECONFIGURE</b> command to reconfigure the filesystem instance.</p> <h2>RETURN VALUE</h2>
<p>On success, a new file descriptor is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The filesystem context associated with <i>fsfd</i> is not in the right state to be used by <b>fsmount</b>().</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> had an invalid flag set.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr_flags</i> had an invalid <b>MOUNT_ATTR_</b><i>*</i> flag set.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The calling process has too many open files to create more.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system has too many open files to create more.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The &quot;anonymous&quot; mount namespace necessary to contain the new mount object could not be allocated, as doing so would exceed the configured per-user limit on the number of mount namespaces in the current user namespace. (See also <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7).)</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate sufficient memory to complete the operation.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have the required <b>CAP_SYS_ADMIN</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.2. glibc 2.36.</p> <h2>EXAMPLES</h2><pre>int fsfd, mntfd, tmpfd;
fsfd = fsopen(&quot;tmpfs&quot;, FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC,
                MOUNT_ATTR_NODEV | MOUNT_ATTR_NOEXEC);
/* Create a new file without attaching the mount object */
tmpfd = openat(mntfd, &quot;tmpfile&quot;, O_CREAT | O_EXCL | O_RDWR, 0600);
unlinkat(mntfd, &quot;tmpfile&quot;, 0);
/* Attach the mount object to &quot;/tmp&quot; */
move_mount(mntfd, &quot;&quot;, AT_FDCWD, &quot;/tmp&quot;, MOVE_MOUNT_F_EMPTY_PATH);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2), <b><a href="/docs/linux/man/2-fsopen/">fsopen</a></b>(2), <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)</p>
