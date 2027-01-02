---
title: "eexecspe(3)"
name: "eexecspe"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eexecspe/"
description: "execs, execsp, execspe – execute a file taking its arguments from a string"
---

<p>execs, execsp, execspe – execute a file taking its arguments from a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
#include &lt;execs.h&gt;
int execs(const char *path, const char *args);
int execse(const char *path, const char *args, char *const envp[]);
int execsp(const char *args);
int execspe(const char *args, char *const envp[]);
int eexecs(const char *path, char *args);
int eexecse(const char *path, char *args, char *const envp[]);
int eexecsp(char *args);
int eexecspe(char *args, char *const envp[]);</code></pre><p>These functions are provided by libexecs and libeexecs. Link with -lexecs or -leexecs.</p><h2>DESCRIPTION</h2>
<p>This group of functions extends the family of <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) provided by the libc. <br/> <b>execs</b>, <b>execse</b>, <b>execsp</b> and <b>execspe</b> are similar to <b><a href="/docs/linux/man/3-execv/">execv</a></b>(3), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3) and <b><a href="/docs/linux/man/3-execvpe/">execvpe</a></b>(3), respectively, but take the command line arguments for the file to execute (and the also the command name for <b>execsp</b>(3) and <b>execspe</b>(3)) by parsing a command string <i>args</i>. <br/> Command arguments in <i>args</i> are delimited by space characters (blank, tabs or new lines). Single or double quotes can be used to delimitate command arguments including spaces and a non quoted backslash (<b>\</b>) is the escape character to protect the next char. <br/> <b>execs</b>, <b>execse</b>, <b>execsp</b> and <b>execspe</b> do not use dynamic allocation but require space on the stack to store an entire copy of <i>args</i>. <b>eexecs</b>, <b>eexecse</b>, <b>eexecsp</b> and <b>eexecspe</b> do not use extra stack space but modify <i>args</i>.</p>
<p>In case the same argv should be used for several exec command, use <b>s2argv</b>(3) to parse the args just once.</p>
 <h2>RETURN VALUE</h2>
<p>These functions return only if an error has occurred. The return value is always -1. The failure cases and errno values are those specified for <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
 <h2>EXAMPLE</h2>
<p>The following program demonstrates the use of <b>execs</b>:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;execs.h&gt;
#define BUFLEN 1024
int main(int argc, char *argv)
{
	char buf[BUFLEN];
	printf(&quot;type in a command and its arguments, e.g. 'ls -l'\n&quot;);
	if (fgets(buf, BUFLEN, stdin) != NULL) {
		execsp(buf);
		printf(&quot;exec error\n&quot;);
	}
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exec/">exec</a></b>(3),<b>s2argv</b>(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHOR</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
