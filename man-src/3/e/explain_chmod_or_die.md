---
title: "explain_chmod_or_die(3)"
name: "explain_chmod_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_chmod_or_die/"
description: "explain_chmod_or_die – change permissions of a file and report errors"
---

<p>explain_chmod_or_die – change permissions of a file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/chmod.h&gt;
void explain_chmod_or_die(const char *pathname, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>The explain_chmod_or_die function is used to call the <i><a href="/docs/linux/man/2-chmod/">chmod</a></i>(2) system call. On failure an explanation will be printed to stderr, obtained from <i>explain_chmod</i>(3), and the the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_chmod_or_die(pathname, mode);</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i><a href="/docs/linux/man/2-chmod/">chmod</a></i>(2) system call.</dd> 
<dt><i>mode</i></dt> 
<dd>The mode, exactly as to be passed to the <i><a href="/docs/linux/man/2-chmod/">chmod</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exit(EXIT_FAILURE)s.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
