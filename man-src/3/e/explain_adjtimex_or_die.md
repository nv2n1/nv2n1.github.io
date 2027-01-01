---
title: "explain_adjtimex_or_die(3)"
name: "explain_adjtimex_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_adjtimex_or_die/"
description: "explain_adjtimex_or_die – tune kernel clock and report errors"
---

<p>explain_adjtimex_or_die – tune kernel clock and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/adjtimex.h&gt;
int explain_adjtimex_or_die(struct timex *data);
int explain_adjtimex_on_error(struct timex *data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_adjtimex_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_adjtimex</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_adjtimex_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_adjtimex</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>data</i></dt> 
<dd>The data, exactly as to be passed to the <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_adjtimex_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_adjtimex_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_adjtimex_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>int result = explain_adjtimex_or_die(data);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2)</dt> 
<dd>tune kernel clock</dd> 
<dt><i>explain_adjtimex</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
