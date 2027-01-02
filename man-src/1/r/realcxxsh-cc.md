---
title: "realcxxsh.cc(1)"
name: "realcxxsh-cc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-realcxxsh-cc/"
description: "realcxxsh.c – A shell for running C++ code"
---

<p>realcxxsh.c – A shell for running C++ code</p> <h2>SYNOPSIS</h2>
<pre><code>realcxxsh.c [g++ options]</code></pre><h2>DESCRIPTION</h2>
<p><b>realcsh.c</b> is an interactive shell that runs C++ source code. A line of input is handled as a line in <b>main()</b> function, and the resulting C++ code is compiled, and executed.</p>
<p>If a line starting with <b>#</b> such as <b>#include &lt;iostream&gt;</b> is entered, it is added to every code after that at the start of sourcecode.</p>
<p>The list of such lines can be seen with <b>##</b></p>
 <h2>EXAMPLES</h2>
<p>The following is an example session</p>

<pre>$ ./realcxxsh.cc 
REAL c++sh: cout &lt;&lt; &quot;Hello world0; 
Hello world
REAL c++sh: system (&quot;pwd&quot;); 
/home/dancer
REAL c++sh: 
</pre> <h2>INTERNALS</h2>
<p>The following is how the C++ code looks like.</p>

<pre>/*BINFMTCXX:
*/
#include &lt;iostream&gt;
int main(int argc, char ** argv)
{
<i>input-line</i>
return 0;
}
</pre> <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/</b></p>
 <h2>SEE ALSO</h2>
<p><b>binfmtc-interpreter</b>(1), <b>realcsh.c</b>(1), <b>realksh.c</b>(8)</p>
