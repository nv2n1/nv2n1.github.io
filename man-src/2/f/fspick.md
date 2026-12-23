---
title: "fspick(2)"
name: "fspick"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fspick/"
description: "fspick – select filesystem for reconfiguration"
---

<p>fspick – select filesystem for reconfiguration</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;          /* Definition of AT_* constants */
#include &lt;sys/mount.h&gt;
int fspick(int dirfd, const char *path, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fspick</b>() system call is part of the suite of file-descriptor-based mount facilities in Linux.</p>
<p><b>fspick</b>() creates a new filesystem configuration context for the extant filesystem instance associated with the path described by <i>dirfd</i> and <i>path</i>, places it into reconfiguration mode (similar to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) with the <b>-o remount</b> option). A new file descriptor associated with the filesystem configuration context is then returned. The calling process must have the <b>CAP_SYS_ADMIN</b> capability in order to create a new filesystem configuration context.</p>
<p>The resultant file descriptor can be used with <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) to specify the desired set of changes to filesystem parameters of the filesystem instance. Once the desired set of changes have been configured, the changes can be effectuated by calling <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) with the <b>FSCONFIG_CMD_RECONFIGURE</b> command. In contrast to the behavior of <b>MS_REMOUNT</b> with <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b>fspick</b>() instantiates the filesystem configuration context with a copy of the extant filesystem's filesystem parameters; thus, subsequent <b>FSCONFIG_CMD_RECONFIGURE</b> operations will only update filesystem parameters explicitly modified with <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2).</p>
<p>As with &quot;*at()&quot; system calls, <b>fspick</b>() uses the <i>dirfd</i> argument in conjunction with the <i>path</i> argument to determine the path to operate on, as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If the pathname given in <i>path</i> is absolute, then <i>dirfd</i> is ignored.</dd> 
<dt>•</dt> 
<dd>If the pathname given in <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b><a href="/docs/linux/man/2-open/">open</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>If the pathname given in <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for a relative pathname). In this case, <i>dirfd</i> must be a directory that was opened for reading (<b>O_RDONLY</b>) or using the <b>O_PATH</b> flag.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is an empty string, and <i>flags</i> contains <b>FSPICK_EMPTY_PATH</b>, then the file descriptor <i>dirfd</i> is operated on directly. In this case, <i>dirfd</i> may refer to any type of file, not just a directory.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why the <i>dirfd</i> argument is useful.</p>
<p><i>flags</i> can be used to control aspects of how <i>path</i> is resolved and properties of the returned file descriptor. A value for <i>flags</i> is constructed by bitwise ORing zero or more of the following constants:</p> <dl> 
<dt><b>FSPICK_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd> 
<dt><b>FSPICK_EMPTY_PATH</b></dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained from <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), or <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2)). In this case, <i>dirfd</i> may refer to any type of file, not just a directory. If <i>dirfd</i> is <b>AT_FDCWD</b>, <b>fspick</b>() will operate on the current working directory of the calling process.</dd> 
<dt><b>FSPICK_SYMLINK_NOFOLLOW</b></dt> 
<dd>Do not follow symbolic links in the terminal component of <i>path</i>. If <i>path</i> references a symbolic link, the returned filesystem context will reference the filesystem that the symbolic link itself resides on.</dd> 
<dt><b>FSPICK_NO_AUTOMOUNT</b></dt> 
<dd>Do not automount the terminal (&quot;basename&quot;) component of <i>path</i> if it is a directory that is an automount point. This allows you to reconfigure an automount point, rather than the location that would be mounted. This flag has no effect if the automount point has already been mounted over.</dd>
</dl> <p>As with filesystem contexts created with <b><a href="/docs/linux/man/2-fsopen/">fsopen</a></b>(2), the file descriptor returned by <b>fspick</b>() may be queried for message strings at any time by calling <b><a href="/docs/linux/man/2-read/">read</a></b>(2) on the file descriptor. (See the &quot;Message retrieval interface&quot; subsection in <b><a href="/docs/linux/man/2-fsopen/">fsopen</a></b>(2) for more details on the message format.)</p> <h2>RETURN VALUE</h2>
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
<dd><i>path</i> is an empty string, but <b>FSPICK_EMPTY_PATH</b> is not specified in <i>flags</i>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of <i>path</i> is not a directory; or <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate sufficient memory to complete the operation.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have the required <b>CAP_SYS_ADMIN</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.2. glibc 2.36.</p> <h2>EXAMPLES</h2>
<p>The following example sets the read-only flag on the filesystem instance referenced by the mount object attached at <i>/tmp</i>.</p>

<pre>int fsfd = fspick(AT_FDCWD, &quot;/tmp&quot;, FSPICK_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_FLAG, &quot;ro&quot;, NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_RECONFIGURE, NULL, NULL, 0);
</pre><p>The above procedure is roughly equivalent to the following mount operation using <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2):</p>

<pre>mount(NULL, &quot;/tmp&quot;, NULL, MS_REMOUNT | MS_RDONLY, NULL);
</pre><p>With the notable caveat that in this example, <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) will clear all other filesystem parameters (such as <b>MS_DIRSYNC</b> or <b>MS_SYNCHRONOUS</b>); <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2) will only modify the <b>ro</b> parameter.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2), <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), <b><a href="/docs/linux/man/2-fsopen/">fsopen</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2), <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2), <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)</p>
