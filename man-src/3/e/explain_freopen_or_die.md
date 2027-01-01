---
title: "explain_freopen_or_die(3)"
name: "explain_freopen_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_freopen_or_die/"
description: "explain_freopen_or_die – open file and report errors"
---

<p>explain_freopen_or_die – open file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/freopen.h&gt;
void explain_freopen_or_die(const char *pathname, const char *flags, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>The explain_freopen_or_die function is used to reopen a file via the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call. On failure it will print an explanation, obtained from the <i>linexplain_freopen</i>(3) function, on the standard error stream and then exit.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_freopen_or_die(pathname, flags, fp);</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The flags, exactly as to be passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>Only ever return on success. Never returns on failure.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
