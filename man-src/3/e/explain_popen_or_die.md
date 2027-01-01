---
title: "explain_popen_or_die(3)"
name: "explain_popen_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_popen_or_die/"
description: "explain_popen_or_die – process I/O and report errors"
---

<p>explain_popen_or_die – process I/O and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/popen.h&gt;
FILE *explain_popen_or_die(const char *command, const char *flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_popen_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_popen</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>FILE *fp = explain_popen_or_die(command, flags);</pre> <dl> 
<dt><i>command</i></dt> 
<dd>The command, exactly as to be passed to the <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The flags, exactly as to be passed to the <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success, see <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) for more information. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-popen/">popen</a></i>(3)</dt> 
<dd>process I/O</dd> 
<dt><i>explain_popen</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
