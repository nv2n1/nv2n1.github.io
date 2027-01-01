---
title: "explain_tempnam_or_die(3)"
name: "explain_tempnam_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_tempnam_or_die/"
description: "explain_tempnam_or_die – create a name for a temporary file and report errors"
---

<p>explain_tempnam_or_die – create a name for a temporary file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/tempnam.h&gt;
char *explain_tempnam_or_die(const char *dir, const char *prefix);
char *explain_tempnam_on_error(const char *dir, const char *prefix);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_tempnam_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_tempnam</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_tempnam_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_tempnam</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>dir</i></dt> 
<dd>The dir, exactly as to be passed to the <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) system call.</dd> 
<dt><i>prefix</i></dt> 
<dd>The prefix, exactly as to be passed to the <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_tempnam_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_tempnam_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_tempnam_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>char *result = explain_tempnam_or_die(dir, prefix);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3)</dt> 
<dd>create a name for a temporary file</dd> 
<dt><i>explain_tempnam</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
