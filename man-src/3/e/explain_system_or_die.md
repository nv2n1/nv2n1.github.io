---
title: "explain_system_or_die(3)"
name: "explain_system_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_system_or_die/"
description: "explain_system_or_die – execute a shell command and report errors"
---

<p>explain_system_or_die – execute a shell command and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/system.h&gt;
void explain_system_or_die(const char *command);
void explain_system_success_or_die(const char *command);
int explain_system_success(const char *command);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to execute commands via the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) function, and report the results.</p> <h3>explain_system_or_die</h3>
<p>void explain_system_or_die(const char *command);</p>
<p>The <b>explain_system_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_system</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int status = explain_system_or_die(command);</pre> <dl> 
<dt><i>command</i></dt> 
<dd>The command, exactly as to be passed to the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success, see <i><a href="/docs/linux/man/3-system/">system</a></i>(3) for more information. On failure, prints an explanation and exits.</dd>
</dl> <h3>explain_system_success_or_die</h3>
<p>void explain_system_success_or_die(const char *command);</p>
<p>The <b>explain_system_success_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call. On failure, including any exit status other than EXIT_SUCCESS, an explanation will be printed to <i>stderr</i>, obtained from <i>explain_system</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_system_success_or_die(command);</pre> <dl> 
<dt><i>command</i></dt> 
<dd>The command, exactly as to be passed to the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h3>explain_system_success</h3>
<p>int explain_system_success(const char *command);</p>
<p>The <b>explain_system_success</b> function is used to call the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call. On failure, including any exit status other than EXIT_SUCCESS, an explanation will be printed to <i>stderr</i>, obtained from <i>explain_system</i>(3). However, the priniting of an error message does <b>not</b> also cause <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2) to be called.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int status = explain_system_success(command);</pre> <dl> 
<dt><i>command</i></dt> 
<dd>The command, exactly as to be passed to the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>the value returned by the <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call. In all cases other than EXIT_SUCCESS, an error message will also have been printed to stderr.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-system/">system</a></i>(3)</dt> 
<dd>execute a shell command</dd> 
<dt><i>explain_system</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-system/">system</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
