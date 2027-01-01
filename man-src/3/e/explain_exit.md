---
title: "explain_exit(3)"
name: "explain_exit"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_exit/"
description: "explain_exit – print an explanation of exit status before exiting"
---

<p>explain_exit – print an explanation of exit status before exiting</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/libexplain.h&gt;
void explain_exit_on_exit(void);
void explain_exit_on_error(void);
void explain_exit_cancel(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>explain_exit_on_exit</i> function may be used to have the calling program print an explanation of its exit status (the value passed to <i><a href="/docs/linux/man/3-exit/">exit</a></i>(3) or the return value from <i>main</i>) immediately before it terminates.</p>
<p>The <i>explain_exit_on_error</i> function may be used to have the calling program print an explanation of its exit status immediately before it terminates, if that exit status is not EXIT_SUCCESS.</p>
<p>The <i>explain_exit_cancel</i> function may be used to cancel the effect of the <i>explain_exit_on_exit</i> or <i>explain_exit_on_error</i> function.</p>
<p>These functions may be called multiple times, and in any order. The last called has precedence. The explanation will never be printed more than once.</p> <h3>Call Exit As Normal</h3>
<p>In order to have the explanation printed, simply call <i><a href="/docs/linux/man/3-exit/">exit</a></i>(3) as normal, or return from <i>main</i> as normal. Do not call any of these functions in order to exit your program, they are called before you exit your program.</p> <h3>Caveat</h3>
<p>This functionality is only available on systems with the <i><a href="/docs/linux/man/3-on_exit/">on_exit</a></i>(3) system call. Unfortunately, the <i><a href="/docs/linux/man/3-atexit/">atexit</a></i>(3) system call is not sufficiently capable, as it does not pass the exit status to the registered function.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-exit/">exit</a></i>(3)</dt> 
<dd>cause normal process termination</dd> 
<dt><i><a href="/docs/linux/man/3-atexit/">atexit</a></i>(3)</dt> 
<dd>register a function to be called at normal process termination</dd> 
<dt><i><a href="/docs/linux/man/3-on_exit/">on_exit</a></i>(3)</dt> 
<dd>register a function to be called at normal process termination</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
