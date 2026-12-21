---

title: "execveat(2)"
name: "execveat"
section: "2"
letter: "e"
url: "/docs/linux/man/2-execveat/"
description: "execveat – execute program relative to a directory file descriptor"
---

<p>execveat – execute program relative to a directory file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fcntl.h&gt;      /* Definition of AT_* constants */
#include &lt;unistd.h&gt;
int execveat(int dirfd, const char *path,
             char *const _Nullable argv[],
             char *const _Nullable envp[],
             int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>execveat</b>() system call executes the program referred to by the combination of <i>dirfd</i> and <i>path</i>. It operates in exactly the same way as <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), except for the differences described in this manual page.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>If <i>path</i> is an empty string and the <b>AT_EMPTY_PATH</b> flag is specified, then the file descriptor <i>dirfd</i> specifies the file to be executed (i.e., <i>dirfd</i> refers to an executable file, rather than a directory).</p>
<p>The <i>flags</i> argument is a bit mask that can include zero or more of the following flags:</p>
<dl> 
<dt><b>AT_EMPTY_PATH</b></dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag).</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If the file identified by <i>dirfd</i> and a non-NULL <i>path</i> is a symbolic link, then the call fails with the error <b>ELOOP</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>execveat</b>() does not return. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The same errors that occur for <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) can also occur for <b>execveat</b>(). The following additional errors can occur for <b>execveat</b>():</p>
<dl> 
<dt><i>path</i></dt> 
<dd>is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>ELOOP</b></dt> 
<dd><i>flags</i> includes <b>AT_SYMLINK_NOFOLLOW</b> and the file identified by <i>dirfd</i> and a non-NULL <i>path</i> is a symbolic link.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The program identified by <i>dirfd</i> and <i>path</i> requires the use of an interpreter program (such as a script starting with &quot;#!&quot;), but the file descriptor <i>dirfd</i> was opened with the <b>O_CLOEXEC</b> flag, with the result that the program file is inaccessible to the launched interpreter. See BUGS.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.19, glibc 2.34.</p> <h2>NOTES</h2>
<p>In addition to the reasons explained in <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), the <b>execveat</b>() system call is also needed to allow <b><a href="/docs/linux/man/3-fexecve/">fexecve</a></b>(3) to be implemented on systems that do not have the <i>/proc</i> filesystem mounted.</p>
<p>When asked to execute a script file, the <i>argv[0]</i> that is passed to the script interpreter is a string of the form <i>/dev/fd/N</i> or <i>/dev/fd/N/P</i>, where <i>N</i> is the number of the file descriptor passed via the <i>dirfd</i> argument. A string of the first form occurs when <b>AT_EMPTY_PATH</b> is employed. A string of the second form occurs when the script is specified via both <i>dirfd</i> and <i>path</i>; in this case, <i>P</i> is the value given in <i>path</i>.</p>
<p>For the same reasons described in <b><a href="/docs/linux/man/3-fexecve/">fexecve</a></b>(3), the natural idiom when using <b>execveat</b>() is to set the close-on-exec flag on <i>dirfd</i>. (But see BUGS.)</p> <h2>BUGS</h2>
<p>The <b>ENOENT</b> error described above means that it is not possible to set the close-on-exec flag on the file descriptor given to a call of the form:</p>

<pre>execveat(fd, &quot;&quot;, argv, envp, AT_EMPTY_PATH);
</pre><p>However, the inability to set the close-on-exec flag means that a file descriptor referring to the script leaks through to the script itself. As well as wasting a file descriptor, this leakage can lead to file-descriptor exhaustion in scenarios where scripts recursively employ <b>execveat</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), <b><a href="/docs/linux/man/3-fexecve/">fexecve</a></b>(3)</p>
