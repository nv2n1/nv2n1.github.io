---
title: "realksh.c(8)"
name: "realksh-c"
section: "8"
letter: "r"
url: "/docs/linux/man/8-realksh-c/"
description: "realksh.c – A shell for running Kernel-mode C code"
---

<p>realksh.c – A shell for running Kernel-mode C code</p> <h2>SYNOPSIS</h2>
<pre><code>realksh.c</code></pre><h2>DESCRIPTION</h2>
<p><b>realksh.c</b> is an interactive shell that runs C source code. A line of input is handled as a line in <b>module_init()</b> function, and the resulting C code is compiled to build a kernel module. The module is then inserted into the kernel, and removed from the kernel. kernel message output prepended with <b>KMSG: </b> is copied to standard out for convenience, so that functions like <b>printk</b> can be used for easy debugging.</p>
<p>If a line starting with <b>#</b> such as <b>#include &lt;stdio.h&gt;</b> is entered, it is added to every code after that at the start of sourcecode.</p>
<p>The list of such lines can be seen with <b>##</b></p>
 <h2>EXAMPLES</h2>
<p>The following is an example session</p>

<pre>$ sudo ./realksh.c
REAL ksh: printk (&quot;hello\n&quot;);
  Building modules, stage 2.
KMSG: &lt;4&gt;hello
REAL ksh: printk (&quot;%x\n&quot;, mfmsr());
  Building modules, stage 2.
KMSG: &lt;4&gt;9032
REAL ksh: printk (&quot;%x\n&quot;, mfspr(SPRN_MMCR0));
  Building modules, stage 2.
KMSG: &lt;4&gt;0
REAL ksh:
</pre> <h2>INTERNALS</h2>
<p>The following is how the C code looks like.</p>

<pre>#include &lt;linux/module.h&gt;
#include &lt;linux/init.h&gt;
MODULE_AUTHOR(&quot;dancerj&quot;);
MODULE_DESCRIPTION(&quot;....&quot;);
MODULE_LICENSE(&quot;GPL&quot;);
static int __init realkshmod2_init(void)
{
<i>input-line</i>
return 0; 
}
static void __exit realkshmod2_cleanup(void)
{
}
module_init(realkshmod2_init);
module_exit(realkshmod2_cleanup);
</pre> <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/</b></p>
 <h2>SEE ALSO</h2>
<p><b>binfmtc-interpreter</b>(1), <b>realcsh.c</b>(1), <b>realcxxsh.cc</b>(1)</p>
