---
title: "pclose_execsp(3)"
name: "pclose_execsp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pclose_execsp/"
description: "popen_nosh, pclose_nosh, popen_execs, pclose_execs – pipe stream to or from a process without using a shell"
---

<p>popen_nosh, pclose_nosh, popen_execs, pclose_execs – pipe stream to or from a process without using a shell</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;execs.h&gt;
FILE *popen_nosh(const char *command, const char *type);
int pclose_nosh(FILE *stream);
FILE *popen_execsp(const char *command, const char *type);
int pclose_execsp(FILE *stream);
FILE *popen_execs(const char *path,const char *command, const char *type);
int pclose_execs(FILE *stream);</code></pre><p>These functions are provided by libexecs. Link with -lexecs.</p><h2>DESCRIPTION</h2>
<p><b>popen_nosh</b>, <b>popen_execsp</b> and <b>pclose_nosh</b> are almost drop in replacement for <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) and <b><a href="/docs/linux/man/3-pclose/">pclose</a></b>(3) provided by the libc. <b>popen_nosh</b> and <b>popen_execsp</b> are synonyms: they parse the command string and run the command directly, without using a shell. <br/> Command arguments in <i>args</i> are delimited by space characters (blank, tabs or new lines). Single or double quotes can be used to delimitate command arguments including spaces and a non quoted backslash (<b>\</b>) is the escape character to protect the next char. The executable file is sought using the PATH environment variable as explained for <b><a href="/docs/linux/man/3-execlp/">execlp</a></b>(3). <br/> <b>pclose_nosh</b> closes a stream opened by <b>popen_nosh</b>. <br/> <b>popen_execs</b> requires the path of the executable to be specified as its first parameter so it does not use the PATH environment variable. <b>pclose_execs</b> closes a stream opened by <b>popen_execs</b>.</p>
 <h2>RETURN VALUE</h2>
<p>These functions have the same return values of <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) and <b><a href="/docs/linux/man/3-pclose/">pclose</a></b>(3).</p>
