---
title: "open_tree_attr(2)"
name: "open_tree_attr"
section: "2"
letter: "o"
url: "/docs/linux/man/2-open_tree_attr/"
description: "open_tree – open path or create detached mount object and attach to fd"
---

<p>open_tree – open path or create detached mount object and attach to fd</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;          /* Definition of AT_* constants */
#include &lt;sys/mount.h&gt;
int open_tree(int dirfd, const char *path, unsigned int flags);
#include &lt;sys/syscall.h&gt;    /* Definition of SYS_* constants */
int syscall(SYS_open_tree_attr,
            int dirfd, const char *path, unsigned int flags,
            struct mount_attr *_Nullable attr, size_t size);</code></pre><p>Note: glibc provides no wrapper for open_tree_attr(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>open_tree</b>() system call is part of the suite of file-descriptor-based mount facilities in Linux.</p>
<dl> 
<dt>•</dt> 
<dd>If <i>flags</i> contains <b>OPEN_TREE_CLONE</b>, <b>open_tree</b>() creates a detached mount object which consists of a bind-mount of the path specified by the <i>path</i>. A new file descriptor associated with the detached mount object is then returned. The mount object is equivalent to a bind-mount that would be created by <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) called with <b>MS_BIND</b>, except that it is tied to a file descriptor and is not mounted onto the filesystem.</dd> 
 
<dd>As with file descriptors returned from <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), the resultant file descriptor can then be used with <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), or other such system calls to do further mount operations.</dd> 
 
<dd>This mount object will be unmounted and destroyed when the file descriptor is closed if it was not otherwise attached to a mount point by calling <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2). This implicit unmount operation is lazy—akin to calling <b><a href="/docs/linux/man/2-umount2/">umount2</a></b>(2) with <b>MNT_DETACH</b>; thus, any existing open references to files from the mount object will continue to work, and the mount object will only be completely destroyed once it ceases to be busy.</dd> 
<dt>•</dt> 
<dd>If <i>flags</i> does not contain <b>OPEN_TREE_CLONE</b>, <b>open_tree</b>() returns a file descriptor that is exactly equivalent to one produced by <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) when called with the same <i>dirfd</i> and <i>path</i>.</dd>
</dl>
<p>In either case, the resultant file descriptor acts the same as one produced by <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with <b>O_PATH</b>, meaning it can also be used as a <i>dirfd</i> argument to &quot;*at()&quot; system calls. However, unlike <b><a href="/docs/linux/man/2-open/">open</a></b>(2) called with <b>O_PATH</b>, automounts will by default be triggered by <b>open_tree</b>() unless <b>AT_NO_AUTOMOUNT</b> is included in <i>flags</i>.</p>
<p>As with &quot;*at()&quot; system calls, <b>open_tree</b>() uses the <i>dirfd</i> argument in conjunction with the <i>path</i> argument to determine the path to operate on, as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If the pathname given in <i>path</i> is absolute, then <i>dirfd</i> is ignored.</dd> 
<dt>•</dt> 
<dd>If the pathname given in <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b><a href="/docs/linux/man/2-open/">open</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>If the pathname given in <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for a relative pathname). In this case, <i>dirfd</i> must be a directory that was opened for reading (<b>O_RDONLY</b>) or using the <b>O_PATH</b> flag.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is an empty string, and <i>flags</i> contains <b>AT_EMPTY_PATH</b>, then the file descriptor <i>dirfd</i> is operated on directly. In this case, <i>dirfd</i> may refer to any type of file, not just a directory.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why the <i>dirfd</i> argument is useful.</p>
<p><i>flags</i> can be used to control aspects of the path lookup and properties of the returned file descriptor. A value for <i>flags</i> is constructed by bitwise ORing zero or more of the following constants:</p> <dl> 
<dt><b>AT_EMPTY_PATH</b></dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained from <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), or from another <b>open_tree</b>() call). In this case, <i>dirfd</i> may refer to any type of file, not just a directory. If <i>dirfd</i> is <b>AT_FDCWD</b>, <b>open_tree</b>() will operate on the current working directory of the calling process. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> 
<dt><b>AT_NO_AUTOMOUNT</b></dt> 
<dd>Do not automount the terminal (&quot;basename&quot;) component of <i>path</i> if it is a directory that is an automount point. This allows you to create a handle to the automount point itself, rather than the location it would mount. This flag has no effect if the mount point has already been mounted over. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If <i>path</i> is a symbolic link, do not dereference it; instead, create either a handle to the link itself or a bind-mount of it. The resultant file descriptor is indistinguishable from one produced by <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) with <b>O_PATH</b>|<b>O_NOFOLLLOW</b>.</dd> 
<dt><b>OPEN_TREE_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd> 
<dt><b>OPEN_TREE_CLONE</b></dt> 
<dd>Rather than creating an <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2)-style <b>O_PATH</b> file descriptor, create a bind-mount of <i>path</i> (akin to <i>mount --bind</i>) as a detached mount object. In order to do this operation, the calling process must have the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>AT_RECURSIVE</b></dt> 
<dd>Create a recursive bind-mount of the path (akin to <i>mount --rbind</i>) as a detached mount object. This flag is only permitted in conjunction with <b>OPEN_TREE_CLONE</b>.</dd>
</dl> <h3>open_tree_attr()</h3>
<p>The <b>open_tree_attr</b>() system call operates in exactly the same way as <b>open_tree</b>(), except for the differences described here.</p>
<p>After performing the same operation as with <b>open_tree</b>(), <b>open_tree_attr</b>() will apply the mount attribute changes described in <i>attr</i> to the file descriptor before it is returned. (See <b><a href="/docs/linux/man/2-mount_attr/">mount_attr</a></b>(2type) for a description of the <i>mount_attr</i> structure. As described in <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), <i>size</i> must be set to <i>sizeof(struct mount_attr)</i> in order to support future extensions.) If <i>attr</i> is NULL, or has <i>attr.attr_clr</i>, <i>attr.attr_set</i>, and <i>attr.propagation</i> all set to zero, then <b>open_tree_attr</b>() has identical behavior to <b>open_tree</b>().</p>
<p>The application of <i>attr</i> to the resultant file descriptor has identical semantics to <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), except for the following extensions and general caveats:</p>
<dl> 
<dt>•</dt> 
<dd>Unlike <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2) called with a regular <b>OPEN_TREE_CLONE</b> detached mount object from <b>open_tree</b>(), <b>open_tree_attr</b>() can specify a different setting for <b>MOUNT_ATTR_IDMAP</b> to the original mount object cloned with <b>OPEN_TREE_CLONE</b>.</dd> 
 
<dd>Adding <b>MOUNT_ATTR_IDMAP</b> to <i>attr.attr_clr</i> will disable ID-mapping for the new mount object; adding <b>MOUNT_ATTR_IDMAP</b> to <i>attr.attr_set</i> will configure the mount object to have the ID-mapping defined by the user namespace referenced by the file descriptor <i>attr.userns_fd</i>. (The semantics of which are identical to when <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2) is used to configure <b>MOUNT_ATTR_IDMAP</b>.)</dd> 
 
<dd>Changing or removing the mapping of an ID-mapped mount is only permitted if a new detached mount object is being created with <i>flags</i> including <b>OPEN_TREE_CLONE</b>.</dd> 
<dt>•</dt> 
<dd>If <i>flags</i> contains <b>AT_RECURSIVE</b>, then the attributes described in <i>attr</i> are applied recursively (just as when <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2) is called with <b>AT_RECURSIVE</b>). However, this applies in addition to the <b>open_tree</b>()-specific behavior regarding <b>AT_RECURSIVE</b>, and thus <i>flags</i> must also contain <b>OPEN_TREE_CLONE</b>.</dd>
</dl>
<p>Note that if <i>flags</i> does not contain <b>OPEN_TREE_CLONE</b>, <b>open_tree_attr</b>() will attempt to modify the mount attributes of the mount object attached at the path described by <i>dirfd</i> and <i>path</i>. As with <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), if said path is not a mount point, <b>open_tree_attr</b>() will return an error.</p> <h2>RETURN VALUE</h2>
<p>On success, a new file descriptor is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for one of the directories in the path prefix of <i>path</i>. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> is NULL or a pointer to a location outside the calling process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links encountered when resolving <i>path</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The calling process has too many open files to create more.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is longer than <b>PATH_MAX</b>.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system has too many open files to create more.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not exist, or is a dangling symbolic link.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>path</i> is an empty string, but <b>AT_EMPTY_PATH</b> is not specified in <i>flags</i>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of <i>path</i> is not a directory, or <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The &quot;anonymous&quot; mount namespace necessary to contain the <b>OPEN_TREE_CLONE</b> detached bind-mount mount object could not be allocated, as doing so would exceed the configured per-user limit on the number of mount namespaces in the current user namespace. (See also <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7).)</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate sufficient memory to complete the operation.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>flags</i> contains <b>OPEN_TREE_CLONE</b> but the calling process does not have the required <b>CAP_SYS_ADMIN</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>open_tree</b>()</dt> 
<dd>Linux 5.2, glibc 2.36.</dd> 
<dt><b>open_tree_attr</b>()</dt> 
<dd>Linux 6.15.</dd>
</dl> <h2>NOTES</h2> <h3>Mount propagation</h3>
<p>The bind-mount mount objects created by <b>open_tree</b>() with <b>OPEN_TREE_CLONE</b> are not associated with the mount namespace of the calling process. Instead, each mount object is placed in a newly allocated &quot;anonymous&quot; mount namespace associated with the calling process.</p>
<p>One of the side-effects of this is that (unlike bind-mounts created with <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2)), mount propagation (as described in <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)) will not be applied to bind-mounts created by <b>open_tree</b>() until the bind-mount is attached with <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), at which point the mount object will be associated with the mount namespace where it was attached and mount propagation will resume. Note that any mount propagation events that occurred before the mount object was attached will <i>not</i> be propagated to the mount object, even after it is attached.</p> <h2>EXAMPLES</h2>
<p>The following examples show how <b>open_tree</b>() can be used in place of more traditional <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) calls with <b>MS_BIND</b>.</p>

<pre>int srcfd = open_tree(AT_FDCWD, &quot;/var&quot;, OPEN_TREE_CLONE);
move_mount(srcfd, &quot;&quot;, AT_FDCWD, &quot;/mnt&quot;, MOVE_MOUNT_F_EMPTY_PATH);
</pre><p>First, a detached bind-mount mount object of <i>/var</i> is created and associated with the file descriptor <i>srcfd</i>. Then, the mount object is attached to <i>/mnt</i> using <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2) with <b>MOVE_MOUNT_F_EMPTY_PATH</b> to request that the detached mount object associated with the file descriptor <i>srcfd</i> be moved (and thus attached) to <i>/mnt</i>.</p>
<p>The above procedure is functionally equivalent to the following mount operation using <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2):</p>

<pre>mount(&quot;/var&quot;, &quot;/mnt&quot;, NULL, MS_BIND, NULL);
</pre><p><b>OPEN_TREE_CLONE</b> can be combined with <b>AT_RECURSIVE</b> to create recursive detached bind-mount mount objects, which in turn can be attached to mount points to create recursive bind-mounts.</p>

<pre>int srcfd = open_tree(AT_FDCWD, &quot;/var&quot;,
                      OPEN_TREE_CLONE | AT_RECURSIVE);
move_mount(srcfd, &quot;&quot;, AT_FDCWD, &quot;/mnt&quot;, MOVE_MOUNT_F_EMPTY_PATH);
</pre><p>The above procedure is functionally equivalent to the following mount operation using <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2):</p>

<pre>mount(&quot;/var&quot;, &quot;/mnt&quot;, NULL, MS_BIND | MS_REC, NULL);
</pre><p>One of the primary benefits of using <b>open_tree</b>() and <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2) over the traditional <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) is that operating with <i>dirfd</i>-style file descriptors is far easier and more intuitive.</p>

<pre>int srcfd = open_tree(100, &quot;&quot;, AT_EMPTY_PATH | OPEN_TREE_CLONE);
move_mount(srcfd, &quot;&quot;, 200, &quot;foo&quot;, MOVE_MOUNT_F_EMPTY_PATH);
</pre><p>The above procedure is roughly equivalent to the following mount operation using <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2):</p>

<pre>mount(&quot;/proc/self/fd/100&quot;,
      &quot;/proc/self/fd/200/foo&quot;,
      NULL, MS_BIND, NULL);
</pre><p>In addition, you can use the file descriptor returned by <b>open_tree</b>() as the <i>dirfd</i> argument to any &quot;*at()&quot; system calls:</p>

<pre>int dirfd, fd;
dirfd = open_tree(AT_FDCWD, &quot;/etc&quot;, OPEN_TREE_CLONE);
fd = openat(dirfd, &quot;passwd&quot;, O_RDONLY);
fchmodat(dirfd, &quot;shadow&quot;, 0000, 0);
close(dirfd);
close(fd);
/* The bind-mount is now destroyed */
</pre><h3>open_tree_attr()</h3>
<p>The following is an example of how <b>open_tree_attr</b>() can be used to take an existing id-mapped mount and construct a new bind-mount mount object with a different <b>MOUNT_ATTR_IDMAP</b> attribute. The resultant detached mount object can be used like any other mount object returned by <b>open_tree</b>().</p>

<pre>int nsfd1, nsfd2;
int mntfd1, mntfd2, mntfd3;
struct mount_attr attr;
mntfd1 = open_tree(AT_FDCWD, &quot;/foo&quot;, OPEN_TREE_CLONE);
/* Configure the id-mapping of mntfd1 */
nsfd1 = open(&quot;/proc/1234/ns/user&quot;, O_RDONLY);
memset(&amp;attr, 0, sizeof(attr));
attr.attr_set = MOUNT_ATTR_IDMAP;
attr.userns_fd = nsfd1;
mount_setattr(mntfd1, &quot;&quot;, AT_EMPTY_PATH, &amp;attr, sizeof(attr));
/* Create a new copy with a different id-mapping */
nsfd2 = open(&quot;/proc/5678/ns/user&quot;, O_RDONLY);
memset(&amp;attr, 0, sizeof(attr));
attr.attr_clr = MOUNT_ATTR_IDMAP;
attr.attr_set = MOUNT_ATTR_IDMAP;
attr.userns_fd = nsfd2;
mntfd2 = open_tree_attr(mntfd1, &quot;&quot;, OPEN_TREE_CLONE,
                        &amp;attr, sizeof(attr));
/* Create a new copy with the id-mapping cleared */
memset(&amp;attr, 0, sizeof(attr));
attr.attr_clr = MOUNT_ATTR_IDMAP;
mntfd3 = open_tree_attr(mntfd1, &quot;&quot;, OPEN_TREE_CLONE,
                        &amp;attr, sizeof(attr));
</pre><p><b>open_tree_attr</b>() can also be used with attached mount objects; the above example is only intended to be illustrative.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2), <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), <b><a href="/docs/linux/man/2-fsopen/">fsopen</a></b>(2), <b><a href="/docs/linux/man/2-fspick/">fspick</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)</p>
