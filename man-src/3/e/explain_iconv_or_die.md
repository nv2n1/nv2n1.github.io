---
title: "explain_iconv_or_die(3)"
name: "explain_iconv_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_iconv_or_die/"
description: "explain_iconv_or_die – perform character set conversion and report errors"
---

<p>explain_iconv_or_die – perform character set conversion and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/iconv.h&gt;
size_t explain_iconv_or_die(iconv_t cd, char **inbuf, size_t *inbytesleft, char **outbuf, size_t *outbytesleft);
size_t explain_iconv_on_error(iconv_t cd, char **inbuf, size_t *inbytesleft, char **outbuf, size_t *outbytesleft);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_iconv_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_iconv</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_iconv_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_iconv</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>cd</i></dt> 
<dd>The cd, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</dd> 
<dt><i>inbuf</i></dt> 
<dd>The inbuf, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</dd> 
<dt><i>inbytesleft</i></dt> 
<dd>The inbytesleft, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</dd> 
<dt><i>outbuf</i></dt> 
<dd>The outbuf, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</dd> 
<dt><i>outbytesleft</i></dt> 
<dd>The outbytesleft, exactly as to be passed to the <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_iconv_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_iconv_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_iconv_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>size_t result = explain_iconv_or_die(cd, inbuf, inbytesleft, outbuf,
    outbytesleft);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3)</dt> 
<dd>perform character set conversion</dd> 
<dt><i>explain_iconv</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
