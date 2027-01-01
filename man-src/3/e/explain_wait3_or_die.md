---
title: "explain_wait3_or_die(3)"
name: "explain_wait3_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_wait3_or_die/"
description: "explain_wait3_or_die – wait for process to change state and report errors"
---

<p>explain_wait3_or_die – wait for process to change state and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/wait3.h&gt;
void explain_wait3_or_die(int *status, int options, struct rusage *rusage);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_wait3_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_wait3</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int pid = explain_wait3_or_die(status, options, rusage);</pre> <dl> 
<dt><i>status</i></dt> 
<dd>The status, exactly as to be passed to the <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) system call.</dd> 
<dt><i>options</i></dt> 
<dd>The options, exactly as to be passed to the <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) system call.</dd> 
<dt><i>rusage</i></dt> 
<dd>The rusage, exactly as to be passed to the <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2)</dt> 
<dd>wait for process to change state</dd> 
<dt><i>explain_wait3</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
