---
title: "fsopen(2)"
name: "fsopen"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fsopen/"
description: "fsopen – create a new filesystem context"
---

<p>fsopen – create a new filesystem context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mount.h&gt;
int fsopen(const char *fsname, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fsopen</b>() system call is part of the suite of file-descriptor-based mount facilities in Linux.</p>
<p><b>fsopen</b>() creates a blank filesystem configuration context within the kernel for the filesystem named by <i>fsname</i> and places it into creation mode. A new file descriptor associated with the filesystem configuration context is then returned. The calling process must have the <b>CAP_SYS_ADMIN</b> capability in order to create a new filesystem configuration context.</p>
<p>A filesystem configuration context is an in-kernel representation of a pending transaction, containing a set of configuration parameters that are to be applied when creating a new instance of a filesystem (or modifying the configuration of an existing filesystem instance, such as when using <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2)).</p>
<p>After obtaining a filesystem configuration context with <b>fsopen</b>(), the general workflow for operating on the context looks like the following:</p>
<dl> 
<dt>(1)</dt> 
<dd>Pass the filesystem context file descriptor to <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) to specify any desired filesystem parameters. This may be done as many times as necessary.</dd> 
<dt>(2)</dt> 
<dd>Pass the same filesystem context file descriptor to <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) with <b>FSCONFIG_CMD_CREATE</b> to create an instance of the configured filesystem.</dd> 
<dt>(3)</dt> 
<dd>Pass the same filesystem context file descriptor to <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2) to create a new detached mount object for the root of the filesystem instance, which is then attached to a new file descriptor. (This also places the filesystem context file descriptor into reconfiguration mode, similar to the mode produced by <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2).) Once a mount object has been created with <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), the filesystem context file descriptor can be safely closed.</dd> 
<dt>(4)</dt> 
<dd>Now that a mount object has been created, you may</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>use the detached mount object file descriptor as a <i>dirfd</i> argument to &quot;*at()&quot; system calls; and/or</dd> 
<dt>•</dt> 
<dd>attach the mount object to a mount point by passing the mount object file descriptor to <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2). This will also prevent the mount object from being unmounted and destroyed when the mount object file descriptor is closed.</dd>
<dd>The mount object file descriptor will remain associated with the mount object even after doing the above operations, so you may repeatedly use the mount object file descriptor with <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2) and/or &quot;*at()&quot; system calls as many times as necessary.</dd></dl>
<p>A filesystem context will move between different modes throughout its lifecycle (such as the creation phase when created with <b>fsopen</b>(), the reconfiguration phase when an existing filesystem instance is selected with <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2), and the intermediate &quot;awaiting-mount&quot; phase between <b>FSCONFIG_CMD_CREATE</b> and <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2)), which has an impact on what operations are permitted on the filesystem context.</p>
<p>The file descriptor returned by <b>fsopen</b>() also acts as a channel for filesystem drivers to provide more comprehensive diagnostic information than is normally provided through the standard <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) interface for system calls. If an error occurs at any time during the workflow mentioned above, calling <b><a href="/docs/linux/man/2-read/">read</a></b>(2) on the filesystem context file descriptor will retrieve any ancillary information about the encountered errors. (See the &quot;Message retrieval interface&quot; section for more details on the message format.)</p>
<p><i>flags</i> can be used to control aspects of the creation of the filesystem configuration context file descriptor. A value for <i>flags</i> is constructed by bitwise ORing zero or more of the following constants:</p> <dl> 
<dt><b>FSOPEN_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl> <p>A list of filesystems supported by the running kernel (and thus a list of valid values for <i>fsname</i>) can be obtained from <i>/proc/filesystems</i>. (See also <b>proc_filesystems</b>(5).)</p> <h3>Message retrieval interface</h3>
<p>When doing operations on a filesystem configuration context, the filesystem driver may choose to provide ancillary information to userspace in the form of message strings.</p>
<p>The filesystem context file descriptors returned by <b>fsopen</b>() and <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2) may be queried for message strings at any time by calling <b><a href="/docs/linux/man/2-read/">read</a></b>(2) on the file descriptor. Each call to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) will return a single message, prefixed to indicate its class:</p> <dl> 
<dt><b>e </b><i>message</i></dt> 
<dd>An error message was logged. This is usually associated with an error being returned from the corresponding system call which triggered this message.</dd> 
<dt><b>w </b><i>message</i></dt> 
<dd>A warning message was logged.</dd> 
<dt><b>i </b><i>message</i></dt> 
<dd>An informational message was logged.</dd>
</dl> <p>Messages are removed from the queue as they are read. Note that the message queue has limited depth, so it is possible for messages to get lost. If there are no messages in the message queue, <b><a href="/docs/linux/man/2-read/">read</a>(2)</b> will return -1 and <i>errno</i> will be set to <b>ENODATA</b>. If the <i>buf</i> argument to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is not large enough to contain the entire message, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) will return -1 and <i>errno</i> will be set to <b>EMSGSIZE</b>. (See BUGS.)</p>
<p>If there are multiple filesystem contexts referencing the same filesystem instance (such as if you call <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2) multiple times for the same mount), each one gets its own independent message queue. This does not apply to multiple file descriptors that are tied to the same underlying open file description (such as those created with <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2)).</p>
<p>Message strings will usually be prefixed by the name of the filesystem or kernel subsystem that logged the message, though this may not always be the case. See the Linux kernel source code for details.</p> <h2>RETURN VALUE</h2>
<p>On success, a new file descriptor is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>fsname</i> is NULL or a pointer to a location outside the calling process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> had an invalid flag set.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The calling process has too many open files to create more.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system has too many open files to create more.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The filesystem named by <i>fsname</i> is not supported by the kernel.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate sufficient memory to complete the operation.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have the required <b>CAP_SYS_ADMIN</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.2. glibc 2.36.</p> <h2>BUGS</h2> <h3>Message retrieval interface and EMSGSIZE</h3>
<p>As described in the &quot;Message retrieval interface&quot; subsection above, calling <b><a href="/docs/linux/man/2-read/">read</a></b>(2) with too small a buffer to contain the next pending message in the message queue for the filesystem configuration context will cause <b><a href="/docs/linux/man/2-read/">read</a></b>(2) to return -1 and set <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) to <b>EMSGSIZE</b>.</p>
<p>However, this failed operation still consumes the message from the message queue. This effectively discards the message silently, as no data is copied into the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) buffer.</p>
<p>Programs should take care to ensure that their buffers are sufficiently large to contain any reasonable message string, in order to avoid silently losing valuable diagnostic information.</p> <h2>EXAMPLES</h2>
<p>To illustrate the workflow for creating a new mount, the following is an example of how to mount an <b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5) filesystem stored on <i>/dev/sdb1</i> onto <i>/mnt</i>.</p>

<pre>int fsfd, mntfd;
fsfd = fsopen(&quot;ext4&quot;, FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;ro&quot;, NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_PATH, &quot;source&quot;, &quot;/dev/sdb1&quot;, AT_FDCWD);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;noatime&quot;, NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;acl&quot;, NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;user_xattr&quot;, NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;iversion&quot;, NULL, 0)
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, MOUNT_ATTR_RELATIME);
move_mount(mntfd, &quot;&quot;, AT_FDCWD, &quot;/mnt&quot;, MOVE_MOUNT_F_EMPTY_PATH);
</pre><p>First, an ext4 configuration context is created and attached to the file descriptor <i>fsfd</i>. Then, a series of parameters (such as the source of the filesystem) are provided using <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2), followed by the filesystem instance being created with <b>FSCONFIG_CMD_CREATE</b>. <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2) is then used to create a new mount object attached to the file descriptor <i>mntfd</i>, which is then attached to the intended mount point using <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2).</p>
<p>The above procedure is functionally equivalent to the following mount operation using <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2):</p>

<pre>mount(&quot;/dev/sdb1&quot;, &quot;/mnt&quot;, &quot;ext4&quot;, MS_RELATIME,
      &quot;ro,noatime,acl,user_xattr,iversion&quot;);
</pre><p>And here's an example of creating a mount object of an NFS server share and setting a Smack security module label. However, instead of attaching it to a mount point, the program uses the mount object directly to open a file from the NFS share.</p>

<pre>int fsfd, mntfd, fd;
fsfd = fsopen(&quot;nfs&quot;, 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, &quot;source&quot;, &quot;example.com/pub&quot;, 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, &quot;nfsvers&quot;, &quot;3&quot;, 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, &quot;rsize&quot;, &quot;65536&quot;, 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, &quot;wsize&quot;, &quot;65536&quot;, 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, &quot;smackfsdef&quot;, &quot;foolabel&quot;, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;rdma&quot;, NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, 0, MOUNT_ATTR_NODEV);
fd = openat(mntfd, &quot;src/linux-5.2.tar.xz&quot;, O_RDONLY);
</pre><p>Unlike the previous example, this operation has no trivial equivalent with <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), as it was not previously possible to create a mount object that is not attached to any mount point.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2), <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)</p>
