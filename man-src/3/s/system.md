---
title: "system(3)"
name: "system"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system/"
description: "system – execute a shell command"
---

<p>system – execute a shell command</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int system(const char *command);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>system</b>() library function behaves as if it used <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) to create a child process that executed the shell command specified in <i>command</i> using <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3) as follows:</p>

<pre>execl(&quot;/bin/sh&quot;, &quot;sh&quot;, &quot;-c&quot;, command, (char *) NULL);
</pre><p><b>system</b>() returns after the command has been completed.</p>
<p>During execution of the command, <b>SIGCHLD</b> will be blocked, and <b>SIGINT</b> and <b>SIGQUIT</b> will be ignored, in the process that calls <b>system</b>(). (These signals will be handled according to their defaults inside the child process that executes <i>command</i>.)</p>
<p>If <i>command</i> is NULL, then <b>system</b>() returns a status indicating whether a shell is available on the system.</p> <h2>RETURN VALUE</h2>
<p>The return value of <b>system</b>() is one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>command</i> is NULL, then a nonzero value if a shell is available, or 0 if no shell is available.</dd> 
<dt>•</dt> 
<dd>If a child process could not be created, or its status could not be retrieved, the return value is -1 and <i>errno</i> is set to indicate the error.</dd> 
<dt>•</dt> 
<dd>If a shell could not be executed in the child process, then the return value is as though the child shell terminated by calling <b>_exit</b>(3) with the status 127.</dd> 
<dt>•</dt> 
<dd>If all system calls succeed, then the return value is the termination status of the child shell used to execute <i>command</i>. (The termination status of a shell is the termination status of the last command it executes.)</dd>
</dl>
<p>In the last two cases, the return value is a &quot;wait status&quot; that can be examined using the macros described in <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2). (i.e., <b>WIFEXITED</b>(), <b>WEXITSTATUS</b>(), and so on).</p>
<p><b>system</b>() does not affect the wait status of any other children.</p> <h2>ERRORS</h2>
<p><b>system</b>() can fail with any of the same errors as <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>system ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>NOTES</h2>
<p><b>system</b>() provides simplicity and convenience: it handles all of the details of calling <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3), and <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2), as well as the necessary manipulations of signals; in addition, the shell performs the usual substitutions and I/O redirections for <i>command</i>. The main cost of <b>system</b>() is inefficiency: additional system calls are required to create the process that runs the shell and to execute the shell.</p>
<p>If the <b>_XOPEN_SOURCE</b> feature test macro is defined (before including <i>any</i> header files), then the macros described in <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) (<b>WEXITSTATUS</b>(), etc.) are made available when including <i>&lt;stdlib.h&gt;</i>.</p>
<p>As mentioned, <b>system</b>() ignores <b>SIGINT</b> and <b>SIGQUIT</b>. This may make programs that call it from a loop uninterruptible, unless they take care themselves to check the exit status of the child. For example:</p>

<pre>while (something) {
    int ret = system(&quot;foo&quot;);
    if (WIFSIGNALED(ret) &amp;&amp;
        (WTERMSIG(ret) == SIGINT || WTERMSIG(ret) == SIGQUIT))
            break;
}
</pre><p>According to POSIX.1, it is unspecified whether handlers registered using <b>pthread_atfork</b>(3) are called during the execution of <b>system</b>(). In the glibc implementation, such handlers are not called.</p>
<p>Before glibc 2.1.3, the check for the availability of <i>/bin/sh</i> was not actually performed if <i>command</i> was NULL; instead it was always assumed to be available, and <b>system</b>() always returned 1 in this case. Since glibc 2.1.3, this check is performed because, even though POSIX.1-2001 requires a conforming implementation to provide a shell, that shell may not be available or executable if the calling program has previously called <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) (which is not specified by POSIX.1-2001).</p>
<p>It is possible for the shell command to terminate with a status of 127, which yields a <b>system</b>() return value that is indistinguishable from the case where a shell could not be executed in the child process.</p> <h3>Caveats</h3>
<p>Do not use <b>system</b>() from a privileged program (a set-user-ID or set-group-ID program, or a program with capabilities) because strange values for some environment variables might be used to subvert system integrity. For example, <b>PATH</b> could be manipulated so that an arbitrary program is executed with privilege. Use the <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) family of functions instead, but not <b><a href="/docs/linux/man/3-execlp/">execlp</a></b>(3) or <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3) (which also use the <b>PATH</b> environment variable to search for an executable).</p>
<p><b>system</b>() will not, in fact, work properly from programs with set-user-ID or set-group-ID privileges on systems on which <i>/bin/sh</i> is bash version 2: as a security measure, bash 2 drops privileges on startup. (Debian uses a different shell, <b><a href="/docs/linux/man/1-dash/">dash</a></b>(1), which does not do this when invoked as <b>sh</b>.)</p>
<p>Any user input that is employed as part of <i>command</i> should be <i>carefully</i> sanitized, to ensure that unexpected shell commands or command options are not executed. Such risks are especially grave when using <b>system</b>() from a privileged program.</p> <h2>BUGS</h2>
<p>If the command name starts with a hyphen, <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) interprets the command name as an option, and the behavior is undefined. (See the <b>-c</b> option to <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).) To work around this problem, prepend the command with a space as in the following call:</p>

<pre>    system(&quot; -unfortunate-command-name&quot;);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
