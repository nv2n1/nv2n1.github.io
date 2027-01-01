---
title: "explain_asprintf_or_die(3)"
name: "explain_asprintf_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_asprintf_or_die/"
description: "explain_asprintf_or_die – print to allocated string and report errors"
---

<p>explain_asprintf_or_die – print to allocated string and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/asprintf.h&gt;
int explain_asprintf_or_die(, ...);
int explain_asprintf_on_error(, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_asprintf_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_asprintf</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_asprintf_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_asprintf</i>(3) function, but still returns to the caller.</p> <h2>RETURN VALUE</h2>
<p>The <b>explain_asprintf_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_asprintf_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_asprintf_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>int result = explain_asprintf_or_die();</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3)</dt> 
<dd>print to allocated string</dd> 
<dt><i>explain_asprintf</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
