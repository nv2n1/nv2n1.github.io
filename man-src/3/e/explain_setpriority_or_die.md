---
title: "explain_setpriority_or_die(3)"
name: "explain_setpriority_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_setpriority_or_die/"
description: "explain_setpriority_or_die – set program scheduling priority and report errors"
---

<p>explain_setpriority_or_die – set program scheduling priority and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/setpriority.h&gt;
void explain_setpriority_or_die(int which, int who, int prio);
int explain_setpriority_on_error(int which, int who, int prio);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_setpriority_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_setpriority</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_setpriority_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_setpriority</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>which</i></dt> 
<dd>The which, exactly as to be passed to the <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call.</dd> 
<dt><i>who</i></dt> 
<dd>The who, exactly as to be passed to the <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call.</dd> 
<dt><i>prio</i></dt> 
<dd>The prio, exactly as to be passed to the <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_setpriority_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_setpriority_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_setpriority_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_setpriority_or_die(which, who, prio);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2)</dt> 
<dd>set program scheduling priority</dd> 
<dt><i>explain_setpriority</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
