---
title: "explain_iconv_open_or_die(3)"
name: "explain_iconv_open_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_iconv_open_or_die/"
description: "explain_iconv_open_or_die – prepare for charset conversion and report errors"
---

<p>explain_iconv_open_or_die – prepare for charset conversion and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/iconv_open.h&gt;
iconv_t explain_iconv_open_or_die(const char *tocode, const char *fromcode);
iconv_t explain_iconv_open_on_error(const char *tocode, const char *fromcode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_iconv_open_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_iconv_open</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_iconv_open_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_iconv_open</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>tocode</i></dt> 
<dd>The tocode, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) system call.</dd> 
<dt><i>fromcode</i></dt> 
<dd>The fromcode, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_iconv_open_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_iconv_open_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_iconv_open_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>iconv_t result = explain_iconv_open_or_die(tocode, fromcode);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3)</dt> 
<dd>allocate descriptor for character set conversion</dd> 
<dt><i>explain_iconv_open</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
