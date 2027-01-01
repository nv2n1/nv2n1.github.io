---
title: "explain_access_or_die(3)"
name: "explain_access_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_access_or_die/"
description: "explain_access_or_die – check permissions for a file and report errors"
---

<p>explain_access_or_die – check permissions for a file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/libexplain.h&gt;
void explain_access_or_die(const char *pathname, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>The explain_access_or_die function is used to call the <i><a href="/docs/linux/man/2-access/">access</a></i>(2) system call and check the result. On failure it prints an explanation of the error, obtained from <i>explain_access</i>(3), and then terminates by calling exit(EXIT_FAILURE).</p>
<p>explain_access_or_die(pathname, mode);</p>
<dl> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i><a href="/docs/linux/man/2-access/">access</a></i>(2) system call.</dd> 
<dt><i>mode</i></dt> 
<dd>The mode, exactly as to be passed to the <i><a href="/docs/linux/man/2-access/">access</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>Only ever return on success. On failure process will exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
