---
title: "fexecve(2)"
name: "fexecve"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fexecve/"
description: "execve, fexecve – execute a file"
---

<p><code>execve</code>, <code>fexecve</code> – execute a file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
execve(const char *path, char *const argv[], char *const envp[]);
int
fexecve(int fd, char *const argv[], char *const envp[]);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>execve</code>() system call transforms the calling process into a new process. The new process is constructed from an ordinary file, whose name is pointed to by <var>path</var>, called the <i>new process file</i>. The <code>fexecve</code>() system call is equivalent to <code>execve</code>() except that the file to be executed is determined by the file descriptor <var>fd</var> instead of a <var>path</var>. This file is either an executable object file, or a file of data for an interpreter. An executable object file consists of an identifying header, followed by pages of data representing the initial program (text) and initialized data pages. Additional pages may be specified by the header to be initialized with zero data; see <a href="/docs/linux/man/5-elf/">elf</a>(5) and a.out(5).</p>
<p>An interpreter file begins with a line of the form:</p>

<p><b>#!</b> <i>interpreter</i> [<i>arg</i>]</p>
<p>When an interpreter file is <b>execve</b>'d, the system actually <b>execve</b>'s the specified <i>interpreter</i>. If the optional <i>arg</i> is specified, it becomes the first argument to the <i>interpreter</i>, and the name of the originally <b>execve</b>'d file becomes the second argument; otherwise, the name of the originally <b>execve</b>'d file becomes the first argument. The original arguments are shifted over to become the subsequent arguments. The zeroth argument is set to the specified <i>interpreter</i>.</p>
<p>The argument <var>argv</var> is a pointer to a null-terminated array of character pointers to null-terminated character strings. These strings construct the argument list to be made available to the new process. At least one argument must be present in the array; by custom, the first element should be the name of the executed program (for example, the last component of <var>path</var>).</p>
<p>The argument <var>envp</var> is also a pointer to a null-terminated array of character pointers to null-terminated strings. A pointer to this array is normally stored in the global variable <var>environ</var>. These strings pass information to the new process that is not directly an argument to the command (see <a href="/docs/linux/man/7-environ/">environ</a>(7)).</p>
<p>File descriptors open in the calling process image remain open in the new process image, except for those for which the close-on-exec flag is set (see <a href="/docs/linux/man/2-close/">close</a>(2) and <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)). Descriptors that remain open are unaffected by <code>execve</code>(). If any of the standard descriptors (0, 1, and/or 2) are closed at the time <code>execve</code>() is called, and the process will gain privilege as a result of set-id semantics, those descriptors will be re-opened automatically. No programs, whether privileged or not, should assume that these descriptors will remain closed across a call to <code>execve</code>().</p>
<p>Signals set to be ignored in the calling process are set to be ignored in the new process. Signals which are set to be caught in the calling process image are set to default action in the new process image. Blocked signals remain blocked regardless of changes to the signal action. The signal stack is reset to be undefined (see <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2) for more information).</p>
<p>If the set-user-ID mode bit of the new process image file is set (see <a href="/docs/linux/man/2-chmod/">chmod</a>(2)), the effective user ID of the new process image is set to the owner ID of the new process image file. If the set-group-ID mode bit of the new process image file is set, the effective group ID of the new process image is set to the group ID of the new process image file. (The effective group ID is the first element of the group list.) The real user ID, real group ID and other group IDs of the new process image remain the same as the calling process image. After any set-user-ID and set-group-ID processing, the effective user ID is recorded as the saved set-user-ID, and the effective group ID is recorded as the saved set-group-ID. These values may be used in changing the effective IDs later (see <a href="/docs/linux/man/2-setuid/">setuid</a>(2)).</p>
<p>The set-ID bits are not honored if the respective file system has the <code>nosuid</code> option enabled or if the new process file is an interpreter file. Syscall tracing is disabled if effective IDs are changed.</p>
<p>The new process also inherits the following attributes from the calling process:</p>

<table> <tr> <td>process ID</td> <td>see <a href="/docs/linux/man/2-getpid/">getpid</a>(2)</td> </tr> <tr> <td>parent process ID</td> <td>see <a href="/docs/linux/man/2-getppid/">getppid</a>(2)</td> </tr> <tr> <td>process group ID</td> <td>see <a href="/docs/linux/man/2-getpgrp/">getpgrp</a>(2)</td> </tr> <tr> <td>access groups</td> <td>see <a href="/docs/linux/man/2-getgroups/">getgroups</a>(2)</td> </tr> <tr> <td>working directory</td> <td>see <a href="/docs/linux/man/2-chdir/">chdir</a>(2)</td> </tr> <tr> <td>root directory</td> <td>see <a href="/docs/linux/man/2-chroot/">chroot</a>(2)</td> </tr> <tr> <td>control terminal</td> <td>see termios(4)</td> </tr> <tr> <td>resource usages</td> <td>see <a href="/docs/linux/man/2-getrusage/">getrusage</a>(2)</td> </tr> <tr> <td>interval timers</td> <td>see <a href="/docs/linux/man/2-getitimer/">getitimer</a>(2)</td> </tr> <tr> <td>resource limits</td> <td>see <a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2)</td> </tr> <tr> <td>file mode mask</td> <td>see <a href="/docs/linux/man/2-umask/">umask</a>(2)</td> </tr> <tr> <td>signal mask</td> <td>see <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a>(2)</td> </tr>
</table>
<p>When a program is executed as a result of an <code>execve</code>() system call, it is entered as follows:</p> <pre>main(argc, argv, envp)
int argc;
char **argv, **envp;</pre> <p>where <var>argc</var> is the number of elements in <var>argv</var> (the ``arg count'') and <var>argv</var> points to the array of character pointers to the arguments themselves.</p>
<p>The <code>fexecve</code>() ignores the file offset of <var>fd</var>. Since execute permission is checked by <code>fexecve</code>(), the file descriptor <var>fd</var> need not have been opened with the <code>O_EXEC</code> flag. However, if the file to be executed denies read permission for the process preparing to do the exec, the only way to provide the <var>fd</var> to <code>fexecve</code>() is to use the <code>O_EXEC</code> flag when opening <var>fd</var>. Note that the file to be executed can not be open for writing.</p> <h2>RETURN VALUES</h2>
<p>As the <code>execve</code>() system call overlays the current process image with a new process image the successful call has no process to return to. If <code>execve</code>() does return to the calling process an error has occurred; the return value will be -1 and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>execve</code>() system call will fail and return to the calling process if:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOEXEC</code>]</dt> 
<dd>When invoking an interpreted script, the length of the first line, inclusive of the <b>#!</b> prefix and terminating newline, exceeds <code>MAXSHELLCMDLEN</code> characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The new process file does not exist.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The new process file is not an ordinary file.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The new process file mode denies execute permission.</dd> 
<dt>[<code>ENOEXEC</code>]</dt> 
<dd>The new process file has the appropriate access permission, but has an invalid magic number in its header.</dd> 
<dt>[<code>ETXTBSY</code>]</dt> 
<dd>The new process file is a pure procedure (shared text) file that is currently open for writing by some process.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The new process requires more virtual memory than is allowed by the imposed maximum (<a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2)).</dd> 
<dt>[<code>E2BIG</code>]</dt> 
<dd>The number of bytes in the new process' argument list is larger than the system-imposed limit. This limit is specified by the sysctl(3) MIB variable <code>KERN_ARGMAX</code>.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The new process file is not as long as indicated by the size values in its header.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var>, <var>argv</var>, or <var>envp</var> arguments point to an illegal address.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl>
<p>In addition, the <code>fexecve</code>() will fail and return to the calling process if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid file descriptor open for executing.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ktrace(1), _exit(2), <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/3-execl/">execl</a>(3), <a href="/docs/linux/man/3-exit/">exit</a>(3), sysctl(3), a.out(5), <a href="/docs/linux/man/5-elf/">elf</a>(5), fdescfs(5), <a href="/docs/linux/man/7-environ/">environ</a>(7), <a href="/docs/linux/man/8-mount/">mount</a>(8)</p> <h2>STANDARDS</h2>
<p>The <code>execve</code>() system call conforms to IEEE Std 1003.1-2001 (“POSIX.1”), with the exception of reopening descriptors 0, 1, and/or 2 in certain circumstances. A future update of the Standard is expected to require this behavior, and it may become the default for non-privileged processes as well. The support for executing interpreted programs is an extension. The <code>fexecve</code>() system call conforms to The Open Group Extended API Set 2 specification.</p> <h2>HISTORY</h2>
<p>The <code>execve</code>() system call appeared in 4.2BSD. The <code>fexecve</code>() system call appeared in FreeBSD 8.0.</p> <h2>CAVEATS</h2>
<p>If a program is <i>setuid</i> to a non-super-user, but is executed when the real <i>uid</i> is ``root'', then the program has some of the powers of a super-user as well.</p>
<p>When executing an interpreted program through <code>fexecve</code>(), kernel supplies /dev/fd/n as a second argument to the interpreter, where <var>n</var> is the file descriptor passed in the <var>fd</var> argument to <code>fexecve</code>(). For this construction to work correctly, the fdescfs(5) filesystem shall be mounted on /dev/fd.</p>
