---
title: "_syscall(2)"
name: "_syscall"
section: "2"
letter: "_"
url: "/docs/linux/man/2-_syscall/"
description: "_syscall – invoking a system call without library support (OBSOLETE)"
---

<p>_syscall – invoking a system call without library support (OBSOLETE)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/unistd.h&gt;
A _syscall macro
desired system call</code></pre><h2>DESCRIPTION</h2>
<p>The important thing to know about a system call is its prototype. You need to know how many arguments, their types, and the function return type. There are seven macros that make the actual call into the system easier. They have the form:</p>

<pre>_syscall<i>X</i>(<i>type</i>,<i>name</i>,<i>type1</i>,<i>arg1</i>,<i>type2</i>,<i>arg2</i>,...)
</pre><p>where</p>
<dl> 
 
<dd><i>X</i> is 0–6, which are the number of arguments taken by the system call</dd> 
 
<dd><i>type</i> is the return type of the system call</dd> 
 
<dd><i>name</i> is the name of the system call</dd> 
 
<dd><i>typeN</i> is the Nth argument's type</dd> 
 
<dd><i>argN</i> is the name of the Nth argument</dd>
</dl>
<p>These macros create a function called <i>name</i> with the arguments you specify. Once you include the _syscall() in your source file, you call the system call by <i>name</i>.</p> <h2>FILES</h2>
<p><i>/usr/include/linux/unistd.h</i></p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Starting around Linux 2.6.18, the _syscall macros were removed from header files supplied to user space. Use <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) instead. (Some architectures, notably ia64, never provided the _syscall macros; on those architectures, <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) was always required.)</p> <h2>NOTES</h2>
<p>The _syscall() macros <i>do not</i> produce a prototype. You may have to create one, especially for C++ users.</p>
<p>System calls are not required to return only positive or negative error codes. You need to read the source to be sure how it will return errors. Usually, it is the negative of a standard error code, for example, -<i>EPERM</i>. The _syscall() macros will return the result <i>r</i> of the system call when <i>r</i> is nonnegative, but will return -1 and set the variable <i>errno</i> to -<i>r</i> when <i>r</i> is negative. For the error codes, see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
<p>When defining a system call, the argument types <i>must</i> be passed by-value or by-pointer (for aggregates like structs).</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;errno.h&gt;
#include &lt;linux/unistd.h&gt;       /* for _syscallX macros/related stuff */
#include &lt;linux/kernel.h&gt;       /* for struct sysinfo */
_syscall1(int, sysinfo, struct sysinfo *, info);
int
main(void)
{
    struct sysinfo s_info;
    int error;
    error = sysinfo(&amp;s_info);
    printf(&quot;code error = %d\n&quot;, error);
    printf(&quot;Uptime = %lds\nLoad: 1 min %lu / 5 min %lu / 15 min %lu\n&quot;
           &quot;RAM: total %lu / free %lu / shared %lu\n&quot;
           &quot;Memory in buffers = %lu\nSwap: total %lu / free %lu\n&quot;
           &quot;Number of processes = %d\n&quot;,
           s_info.uptime, s_info.loads[0],
           s_info.loads[1], s_info.loads[2],
           s_info.totalram, s_info.freeram,
           s_info.sharedram, s_info.bufferram,
           s_info.totalswap, s_info.freeswap,
           s_info.procs);
    exit(EXIT_SUCCESS);
}
</pre> <h3>Sample output</h3>
<pre>code error = 0
uptime = 502034s
Load: 1 min 13376 / 5 min 5504 / 15 min 1152
RAM: total 15343616 / free 827392 / shared 8237056
Memory in buffers = 5066752
Swap: total 27881472 / free 24698880
Number of processes = 40
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-intro/">intro</a></b>(2), <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)</p>
