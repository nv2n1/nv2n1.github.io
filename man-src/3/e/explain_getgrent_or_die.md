---
title: "explain_getgrent_or_die(3)"
name: "explain_getgrent_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_getgrent_or_die/"
description: "explain_getgrent_or_die – get group file entry and report errors"
---

<p>explain_getgrent_or_die – get group file entry and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/getgrent.h&gt;
struct group *explain_getgrent_or_die(void);
struct group *explain_getgrent_on_error(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_getgrent_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_getgrent</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_getgrent_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_getgrent</i>(3) function, but still returns to the caller.</p> <h2>RETURN VALUE</h2>
<p>The <b>explain_getgrent_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_getgrent_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_getgrent_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>struct group *result = explain_getgrent_or_die();</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3)</dt> 
<dd>get group file entry</dd> 
<dt><i>explain_getgrent</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
