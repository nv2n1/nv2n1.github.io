---

title: "execvpe(3)"
name: "execvpe"
section: "3"
letter: "e"
url: "/docs/linux/man/3-execvpe/"
description: "execl, execlp, execle, execv, execvp, execvpe – execute a file"
---

<p>execl, execlp, execle, execv, execvp, execvpe – execute a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
extern char **environ;
int execl(const char *path, const char *arg, ...
                /*, (char *) NULL */);
int execlp(const char *file, const char *arg, ...
                /*, (char *) NULL */);
int execle(const char *path, const char *arg, ...
                /*, (char *) NULL, char *const envp[] */);
int execv(const char *path, char *const argv[]);
int execvp(const char *file, char *const argv[]);
int execvpe(const char *file, char *const argv[], char *const envp[]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>execvpe():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>exec</b>() family of functions replaces the current process image with a new process image. The functions described in this manual page are layered on top of <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). (See the manual page for <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) for further details about the replacement of the current process image.)</p>
<p>The initial argument for these functions is the name of a file that is to be executed.</p>
<p>The functions can be grouped based on the letters following the &quot;exec&quot; prefix.</p> <h3>l - execl(), execlp(), execle()</h3>
<p>The <i>const char *arg</i> and subsequent ellipses can be thought of as <i>arg0</i>, <i>arg1</i>, ..., <i>argn</i>. Together they describe a list of one or more pointers to null-terminated strings that represent the argument list available to the executed program. The first argument, by convention, should point to the filename associated with the file being executed. The list of arguments <i>must</i> be terminated by a null pointer, and, since these are variadic functions, this pointer must be cast <i>(char *) NULL</i>.</p>
<p>By contrast with the 'l' functions, the 'v' functions (below) specify the command-line arguments of the executed program as a vector.</p> <h3>v - execv(), execvp(), execvpe()</h3>
<p>The <i>char *const argv[]</i> argument is an array of pointers to null-terminated strings that represent the argument list available to the new program. The first argument, by convention, should point to the filename associated with the file being executed. The array of pointers <i>must</i> be terminated by a null pointer.</p> <h3>e - execle(), execvpe()</h3>
<p>The environment of the new process image is specified via the argument <i>envp</i>. The <i>envp</i> argument is an array of pointers to null-terminated strings and <i>must</i> be terminated by a null pointer.</p>
<p>All other <b>exec</b>() functions (which do not include 'e' in the suffix) take the environment for the new process image from the external variable <i>environ</i> in the calling process.</p> <h3>p - execlp(), execvp(), execvpe()</h3>
<p>These functions duplicate the actions of the shell in searching for an executable file if the specified filename does not contain a slash (/) character. The file is sought in the colon-separated list of directory pathnames specified in the <b>PATH</b> environment variable. If this variable isn't defined, the path list defaults to a list that includes the directories returned by <i>confstr(_CS_PATH)</i> (which typically returns the value &quot;/bin:/usr/bin&quot;) and possibly also the current working directory; see VERSIONS for further details.</p>
<p><b>execvpe</b>() searches for the program using the value of <b>PATH</b> from the caller's environment, not from the <i>envp</i> argument.</p>
<p>If the specified filename includes a slash character, then <b>PATH</b> is ignored, and the file at the specified pathname is executed.</p>
<p>In addition, certain errors are treated specially.</p>
<p>If permission is denied for a file (the attempted <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) failed with the error <b>EACCES</b>), these functions will continue searching the rest of the search path. If no other file is found, however, they will return with <i>errno</i> set to <b>EACCES</b>.</p>
<p>If the header of a file isn't recognized (the attempted <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) failed with the error <b>ENOEXEC</b>), these functions will execute the shell (<i>/bin/sh</i>) with the path of the file as its first argument. (If this attempt fails, no further searching is done.)</p>
<p>All other <b>exec</b>() functions (which do not include 'p' in the suffix) take as their first argument a (relative or absolute) pathname that identifies the program to be executed.</p> <h2>RETURN VALUE</h2>
<p>The <b>exec</b>() functions return only if an error has occurred. The return value is -1, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>All of these functions may fail and set <i>errno</i> for any of the errors specified for <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>execl (), execle (), execv ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>execlp (), execvp (), execvpe ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The default search path (used when the environment does not contain the variable <b>PATH</b>) shows some variation across systems. It generally includes <i>/bin</i> and <i>/usr/bin</i> (in that order) and may also include the current working directory. On some other systems, the current working is included after <i>/bin</i> and <i>/usr/bin</i>, as an anti-Trojan-horse measure. The glibc implementation long followed the traditional default where the current working directory is included at the start of the search path. However, some code refactoring during the development of glibc 2.24 caused the current working directory to be dropped altogether from the default search path. This accidental behavior change is considered mildly beneficial, and won't be reverted.</p>
<p>The behavior of <b>execlp</b>() and <b>execvp</b>() when errors occur while attempting to execute the file is historic practice, but has not traditionally been documented and is not specified by the POSIX standard. BSD (and possibly other systems) do an automatic sleep and retry if <b>ETXTBSY</b> is encountered. Linux treats it as a hard error and returns immediately.</p>
<p>Traditionally, the functions <b>execlp</b>() and <b>execvp</b>() ignored all errors except for the ones described above and <b>ENOMEM</b> and <b>E2BIG</b>, upon which they returned. They now return if any error other than the ones described above occurs.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>environ</b></dt> 
 
<dt><b>execl</b>()</dt> 
 
<dt><b>execlp</b>()</dt> 
 
<dt><b>execle</b>()</dt> 
 
<dt><b>execv</b>()</dt> 
 
<dt><b>execvp</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>execvpe</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>environ</b></dt> 
 
<dt><b>execl</b>()</dt> 
 
<dt><b>execlp</b>()</dt> 
 
<dt><b>execle</b>()</dt> 
 
<dt><b>execv</b>()</dt> 
 
<dt><b>execvp</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>execvpe</b>()</dt> 
<dd>glibc 2.11.</dd>
</dl> <h2>BUGS</h2>
<p>Before glibc 2.24, <b>execl</b>() and <b>execle</b>() employed <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) internally and were consequently not async-signal-safe, in violation of the requirements of POSIX.1. This was fixed in glibc 2.24.</p> <h3>Architecture-specific details</h3>
<p>On sparc and sparc64, <b>execv</b>() is provided as a system call by the kernel (with the prototype shown above) for compatibility with SunOS. This function is <i>not</i> employed by the <b>execv</b>() wrapper function on those architectures.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2), <b><a href="/docs/linux/man/3-fexecve/">fexecve</a></b>(3), <b><a href="/docs/linux/man/3-system/">system</a></b>(3), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)</p>
