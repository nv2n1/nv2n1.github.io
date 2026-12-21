---

title: "fexecve(3)"
name: "fexecve"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fexecve/"
description: "fexecve – execute program specified via file descriptor"
---

<p>fexecve – execute program specified via file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int fexecve(int fd, char *const argv[], char *const envp[]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fexecve():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>fexecve</b>() performs the same task as <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), with the difference that the file to be executed is specified via a file descriptor, <i>fd</i>, rather than via a pathname. The file descriptor <i>fd</i> must be opened read-only (<b>O_RDONLY</b>) or with the <b>O_PATH</b> flag and the caller must have permission to execute the file that it refers to.</p> <h2>RETURN VALUE</h2>
<p>A successful call to <b>fexecve</b>() never returns. On error, the function does return, with a result value of -1, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Errors are as for <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), with the following additions:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is not a valid file descriptor, or <i>argv</i> is NULL, or <i>envp</i> is NULL.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The close-on-exec flag is set on <i>fd</i>, and <i>fd</i> refers to a script. See BUGS.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The kernel does not provide the <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2) system call, and the <i>/proc</i> filesystem could not be accessed.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fexecve ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.3.2.</p>
<p>On Linux with glibc versions 2.26 and earlier, <b>fexecve</b>() is implemented using the <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) filesystem, so <i>/proc</i> needs to be mounted and available at the time of the call. Since glibc 2.27, if the underlying kernel supports the <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2) system call, then <b>fexecve</b>() is implemented using that system call, with the benefit that <i>/proc</i> does not need to be mounted.</p> <h2>NOTES</h2>
<p>The idea behind <b>fexecve</b>() is to allow the caller to verify (checksum) the contents of an executable before executing it. Simply opening the file, checksumming the contents, and then doing an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) would not suffice, since, between the two steps, the filename, or a directory prefix of the pathname, could have been exchanged (by, for example, modifying the target of a symbolic link). <b>fexecve</b>() does not mitigate the problem that the <i>contents</i> of a file could be changed between the checksumming and the call to <b>fexecve</b>(); for that, the solution is to ensure that the permissions on the file prevent it from being modified by malicious users.</p>
<p>The natural idiom when using <b>fexecve</b>() is to set the close-on-exec flag on <i>fd</i>, so that the file descriptor does not leak through to the program that is executed. This approach is natural for two reasons. First, it prevents file descriptors being consumed unnecessarily. (The executed program normally has no need of a file descriptor that refers to the program itself.) Second, if <b>fexecve</b>() is used recursively, employing the close-on-exec flag prevents the file descriptor exhaustion that would result from the fact that each step in the recursion would cause one more file descriptor to be passed to the new program. (But see BUGS.)</p> <h2>BUGS</h2>
<p>If <i>fd</i> refers to a script (i.e., it is an executable text file that names a script interpreter with a first line that begins with the characters <i>#!</i>) and the close-on-exec flag has been set for <i>fd</i>, then <b>fexecve</b>() fails with the error <b>ENOENT</b>. This error occurs because, by the time the script interpreter is executed, <i>fd</i> has already been closed because of the close-on-exec flag. Thus, the close-on-exec flag can't be set on <i>fd</i> if it refers to a script, leading to the problems described in NOTES.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2)</p>
