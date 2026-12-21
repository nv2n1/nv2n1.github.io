---
title: "pclose(3)"
name: "pclose"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pclose/"
description: "popen, pclose – pipe stream to or from a process"
---

<p>popen, pclose – pipe stream to or from a process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
FILE *popen(const char *command, const char *type);
int pclose(FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>popen(), pclose():</p><pre><code>    _POSIX_C_SOURCE &gt;= 2
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>popen</b>() function opens a process by creating a pipe, forking, and invoking the shell. Since a pipe is by definition unidirectional, the <i>type</i> argument may specify only reading or writing, not both; the resulting stream is correspondingly read-only or write-only.</p>
<p>The <i>command</i> argument is a pointer to a null-terminated string containing a shell command line. This command is passed to <i>/bin/sh</i> using the <b>-c</b> flag; interpretation, if any, is performed by the shell.</p>
<p>The <i>type</i> argument is a pointer to a null-terminated string which must contain either the letter 'r' for reading or the letter 'w' for writing. Since glibc 2.9, this argument can additionally include the letter 'e', which causes the close-on-exec flag (<b>FD_CLOEXEC</b>) to be set on the underlying file descriptor; see the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</p>
<p>The return value from <b>popen</b>() is a normal standard I/O stream in all respects save that it must be closed with <b>pclose</b>() rather than <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3). Writing to such a stream writes to the standard input of the command; the command's standard output is the same as that of the process that called <b>popen</b>(), unless this is altered by the command itself. Conversely, reading from the stream reads the command's standard output, and the command's standard input is the same as that of the process that called <b>popen</b>().</p>
<p>Note that output <b>popen</b>() streams are block buffered by default.</p>
<p>The <b>pclose</b>() function waits for the associated process to terminate and returns the exit status of the command as returned by <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p><b>popen</b>(): on success, returns a pointer to an open stream that can be used to read or write to the pipe; if the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) or <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) calls fail, or if the function cannot allocate memory, NULL is returned.</p>
<p><b>pclose</b>(): on success, returns the exit status of the command; if <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2) returns an error, or some other error is detected, -1 is returned.</p>
<p>On failure, both functions set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <b>popen</b>() function does not set <i>errno</i> if memory allocation fails. If the underlying <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) or <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) fails, <i>errno</i> is set to indicate the error. If the <i>type</i> argument is invalid, and this condition is detected, <i>errno</i> is set to <b>EINVAL</b>.</p>
<p>If <b>pclose</b>() cannot obtain the child status, <i>errno</i> is set to <b>ECHILD</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>popen (), pclose ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The 'e' value for <i>type</i> is a Linux extension.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p>Carefully read Caveats in <b><a href="/docs/linux/man/3-system/">system</a></b>(3).</p> <h2>BUGS</h2>
<p>Since the standard input of a command opened for reading shares its seek offset with the process that called <b>popen</b>(), if the original process has done a buffered read, the command's input position may not be as expected. Similarly, the output from a command opened for writing may become intermingled with that of the original process. The latter can be avoided by calling <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3) before <b>popen</b>().</p>
<p>Failure to execute the shell is indistinguishable from the shell's failure to execute the command, or an immediate exit of the command. The only hint is an exit status of 127.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <b><a href="/docs/linux/man/3-system/">system</a></b>(3)</p>
