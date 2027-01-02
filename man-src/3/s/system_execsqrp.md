---
title: "system_execsqrp(3)"
name: "system_execsqrp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system_execsqrp/"
description: "system_safe, system_execs, system_nosh – execute a command with its arguments from a string without using a shell"
---

<p>system_safe, system_execs, system_nosh – execute a command with its arguments from a string without using a shell</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
#include &lt;execs.h&gt;
int system_safe(const char *command);
int system_execsp(const char *command);
int system_execsa(const char *command);
int system_execs(const char *path, char const *command);
int system_execsrp(const char *command, int redir[3]);
int system_execsra(const char *command, int redir[3]);
int system_execsr(const char *path, char const *command, int redir[3]);
int system_nosh(const char *command);
int system_execsqp(const char *command);
int system_execsqa(const char *command);
int system_execsqrp(const char *command, int redir[3]);
int system_execsqra(const char *command, int redir[3]);</code></pre><p>These functions are provided by libexecs. Link with -lexecs.</p><h2>DESCRIPTION</h2>
<p><b>system_safe</b> is a safe replacement for <b><a href="/docs/linux/man/3-system/">system</a></b>(3) provided by the libc. <b>system_safe</b> parses the command string and runs the command directly, without using a shell. The command must be specified as an absolute pathname. <b>system_safe</b> does not support variables as argument. <br/> Command arguments in <i>args</i> are delimited by space characters (blank, tabs or new lines). Single or double quotes can be used to delimitate command arguments including spaces and a non quoted backslash (<b>\</b>) is the escape character to protect the next char. <br/> <b>system_execsa</b> is like <b>system_safe</b> supporting also variables as arguments. When an argument of a command is a dollar sign followed by a name (e.g. $USER) s2argv puts the output of the s2argv_getvar function instead. (It is possible for example to assign s2argv_getvar=getenv. For security reasons, the function is NULL by default and all variables get replaced with an empty string. Programmers can use their own custom function instead) <br/> In <b>system_execsp</b> the executable file is sought using the PATH environment variable as explained for <b><a href="/docs/linux/man/3-execlp/">execlp</a></b>(3). <br/> <b>system_execs</b> requires the path of the executable to be specified as its first parameter so it does not use the PATH environment variable. <br/> <b>system_execsr</b>, <b>system_execsrp</b> and <b>system_execsra</b> works as their couterparts without the 'r', but they permit the redirection of standard input, output and error streams. Their last parameter is an array of three integers. The standard input of the command will be redirected to <b>redir[0]</b> if it is positive, the standard output to <b>redir[1]</b> if it is not negative and different from 1, the standard error to <b>redir[2]</b> if it is not negative and different from 2. <br/> <b>system_execsra</b> does not use the PATH variable, argv[0] must be specified as a full pathname. <br/> <b>system_nosh</b>, <b>system_execsqp</b>, <b>system_execsqa</b>, <b>system_execsqrp</b> and <b>system_execsqra</b> can run sequences of commands separated by semicolons (<b>;</b>). The first command returning a non-zero exit status breaks the sequence. <br/> <b>system_nosh</b> is an almost drop in replacement for <b><a href="/docs/linux/man/3-system/">system</a></b>(3) provided by the libc. (<b>system_execsqp</b> and <b>system_nosh</b> are synonyms).</p> <h2>RETURN VALUE</h2>
<p>These functions have the same return values of <b><a href="/docs/linux/man/3-system/">system</a></b>(3). When running a sequence of commands, it returns the &quot;wait status&quot; of the first command returning a non-zero value. If the return value is zero it means that all the commands of the sequence succeeded.</p> <h2>EXAMPLE</h2>
<p>The following program shows the usage of <b>system_nosh</b>:</p>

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
		system_nosh(buf);
		printf(&quot;Command done\n&quot;);
	}
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-system/">system</a></b>(3),<b>execs</b>(3),<b>s2argv</b>(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHOR</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
