---
title: "explain_waitpid_or_die(3)"
name: "explain_waitpid_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_waitpid_or_die/"
description: "explain_waitpid_or_die – wait for process to change state and report errors"
---

<p>explain_waitpid_or_die – wait for process to change state and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/waitpid.h&gt;
int pid = explain_waitpid_or_die(int pid, int *status, int options);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_waitpid_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_waitpid</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_waitpid_or_die(pid, status, options);</pre> <dl> 
<dt><i>pid</i></dt> 
<dd>The pid, exactly as to be passed to the <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) system call.</dd> 
<dt><i>status</i></dt> 
<dd>The status, exactly as to be passed to the <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) system call.</dd> 
<dt><i>options</i></dt> 
<dd>The options, exactly as to be passed to the <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2)</dt> 
<dd>wait for process to change state</dd> 
<dt><i>explain_waitpid</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
