---
title: "system_eexecsp(3)"
name: "system_eexecsp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system_eexecsp/"
description: "esystem, system_eexecsp – execute a command with its arguments from a string without using a shell"
---

<p>esystem, system_eexecsp – execute a command with its arguments from a string without using a shell</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
#include &lt;execs.h&gt;
int esystem(const char *command);
int system_eexecsp(const char *command);</code></pre><p>These functions are provided by libexecs and libeexecs. Link with -lexecs or -leexecs.</p><h2>DESCRIPTION</h2>
<p><b>esystem</b> is an almost drop in replacement for <b><a href="/docs/linux/man/3-system/">system</a></b>(3) provided by the libc. <b>esystem</b> parses the command string and runs the command directly, without using a shell. (<b>system_eexecsp</b> and <b>esystem</b> are synonyms). <br/> Command arguments in <i>args</i> are delimited by space characters (blank, tabs or new lines). Single or double quotes can be used to delimitate command arguments including spaces and a non quoted backslash (<b>\</b>) is the escape character to protect the next char. The executable file is sought using the PATH environment variable as explained for <b><a href="/docs/linux/man/3-execlp/">execlp</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>These functions have the same return values of <b><a href="/docs/linux/man/3-system/">system</a></b>(3).</p> <h2>EXAMPLE</h2>
<p>The following program shows the usage of <b>esystem</b>:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;execs.h&gt;
#define BUFLEN 1024
int main(int argc, char *argv)
{
	char buf[BUFLEN];
	printf(&quot;type in a command and its arguments, e.g. 'ls -l'\n&quot;);
	while (fgets(buf, BUFLEN, stdin) != NULL) {
		printf(&quot;Command: '%s' \n&quot;,buf);
		esystem(buf);
		printf(&quot;Command done\n&quot;);
	}
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-system/">system</a></b>(3),<b>execs</b>(3),<b>s2argv(3),</b>system_nosh(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHOR</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
