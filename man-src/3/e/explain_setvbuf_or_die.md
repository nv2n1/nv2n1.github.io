---
title: "explain_setvbuf_or_die(3)"
name: "explain_setvbuf_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_setvbuf_or_die/"
description: "explain_setvbuf_or_die – stream buffering operations and report errors"
---

<p>explain_setvbuf_or_die – stream buffering operations and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/setvbuf.h&gt;
void explain_setvbuf_or_die(FILE *fp, char *data, int mode, size_t size);
int explain_setvbuf_on_error(FILE *fp, char *data, int mode, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_setvbuf_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_setvbuf</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_setvbuf_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_setvbuf</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The data, exactly as to be passed to the <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call.</dd> 
<dt><i>mode</i></dt> 
<dd>The mode, exactly as to be passed to the <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The size, exactly as to be passed to the <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_setvbuf_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_setvbuf_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_setvbuf_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_setvbuf_or_die(fp, data, mode, size);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3)</dt> 
<dd>stream buffering operations</dd> 
<dt><i>explain_setvbuf</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2010 Peter Miller</p>
