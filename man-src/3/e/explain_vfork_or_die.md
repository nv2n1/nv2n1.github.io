---
title: "explain_vfork_or_die(3)"
name: "explain_vfork_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_vfork_or_die/"
description: "explain_vfork_or_die – create a child process and report errors"
---

<p>explain_vfork_or_die – create a child process and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/vfork.h&gt;
pid_t explain_vfork_or_die(void);
pid_t explain_vfork_on_error(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_vfork_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_vfork</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_vfork_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_vfork</i>(3) function, but still returns to the caller.</p> <h2>RETURN VALUE</h2>
<p>The <b>explain_vfork_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_vfork_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_vfork_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>pid_t result = explain_vfork_or_die();</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2)</dt> 
<dd>create a child process and block parent</dd> 
<dt><i>explain_vfork</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
