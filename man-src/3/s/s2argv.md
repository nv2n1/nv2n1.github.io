---
title: "s2argv(3)"
name: "s2argv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s2argv/"
description: "s2argv – convert a command string in an argv array"
---

<p>s2argv – convert a command string in an argv array</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;execs.h&gt;
char **s2argv(const char *args);
void s2argv_free(char **argv);
size_t s2argvlen(char **argv);
size_t s2argc(char **argv);
typedef char * (* s2argv_getvar_t) (const char *name);
extern s2argv_getvar_t s2argv_getvar;</code></pre><p>These functions are provided by libexecs and libeexecs. Link with -lexecs or -leexecs.</p><h2>DESCRIPTION</h2>
<p><b>s2argv</b> convert a command string in an argv array for <b><a href="/docs/linux/man/3-execv/">execv</a></b>(3), <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3) or <b><a href="/docs/linux/man/3-execvpe/">execvpe</a></b>(3). Single or double quotes can be used to delimitate command arguments including spaces and a non quoted backslash (<b>\</b>) is the escape character to protect the next char. <br/> <b>s2argv</b> can parse several commands separated by semicolons (<b>;</b>). The argv of each command is terminated by a NULL element, one further NULL element tags the end of the array returned by s2argv. <br/> <b>s2argv</b> supports variables as arguments. When an argument of a command is a dollar sign followed by a name (e.g. $USER) <b>s2argv</b> puts the output of the <b>s2argv_getvar</b> function instead. (It is possible for example to assign <b>s2argv_getvar=getenv</b>. For security reasons, the function is NULL by default and all variables get replaced with an empty string. Programmers can use their own custom function instead).</p>
<p><b>s2argv_free</b> frees the memory that was allocated by <b>s2argv</b>.</p>
<p><b>s2argvlen</b> returns the sum of the <b>s2argc</b> for all the commands, including the trailing NULLs that separate them.</p>
<p><b>s2argc</b> returns the number of arguemnts of the (first) command returned by <b>s2argv</b>. (The beginning of the next argv is <b>argv+s2argc(argv)+1</b>).</p> <h2>RETURN VALUE</h2>
<p><b>s2argv</b> returns a dynamically allocated argv, ready to be used as an argument to <b><a href="/docs/linux/man/3-execv/">execv</a></b>(3), <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3) or <b><a href="/docs/linux/man/3-execvpe/">execvpe</a></b>(3). The return value of <b>s2argv</b> should be freed by <b>s2argv_free</b> in case the exec command does not succeed.</p> <h2>EXAMPLE</h2>
<p>The following program demonstrates the use of <b>s2argv</b>:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;execs.h&gt;
#define BUFLEN 1024
int main(int argc, char *argv)
{
	char buf[BUFLEN];
	printf(&quot;type in a command and its arguments, e.g. 'ls -l'\n&quot;);
	if (fgets(buf, BUFLEN, stdin) != NULL) {
		char **argv=s2argv(buf);
		execvp(argv[0], argv);
		s2argv_free(argv);
		printf(&quot;exec error\n&quot;);
	}
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exec/">exec</a></b>(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHOR</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
