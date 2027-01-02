---
title: "realcsh.c(1)"
name: "realcsh-c"
section: "1"
letter: "r"
url: "/docs/linux/man/1-realcsh-c/"
description: "realcsh.c – A shell for running C code"
---

<p>realcsh.c – A shell for running C code</p> <h2>SYNOPSIS</h2>
<pre><code>realcsh.c [gcc options]</code></pre><h2>DESCRIPTION</h2>
<p><b>realcsh.c</b> is an interactive shell that runs C source code. A line of input is handled as a line in <b>main()</b> function, and the resulting C code is compiled, and executed.</p>
<p>If a line starting with <b>#</b> such as <b>#include &lt;stdio.h&gt;</b> is entered, it is added to every code after that at the start of sourcecode.</p>
<p>The list of such lines can be seen with <b>##</b></p>
 <h2>EXAMPLES</h2>
<p>The following is an example session</p>

<pre>$ realcsh.c
REAL csh: printf(&quot;hello world\n&quot;);
hello world
REAL csh: system (&quot;pwd&quot;);
/home/dancer/
</pre> <h2>INTERNALS</h2>
<p>The following is how the C code looks like.</p>

<pre>/*BINFMTC:
*/
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdio.h&gt;
int main(int argc, char ** argv)
{
<i>input-line</i>
return 0;
}
</pre> <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/</b></p>
 <h2>SEE ALSO</h2>
<p><b>binfmtc-interpreter</b>(1), <b>realksh.c</b>(1), <b>realcxxsh.cc</b>(1)</p>
