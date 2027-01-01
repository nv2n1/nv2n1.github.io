---
title: "explain_open_or_die(3)"
name: "explain_open_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_open_or_die/"
description: "explain_open_or_die – open file and report errors"
---

<p>explain_open_or_die – open file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;libexplain/open.h&gt;
int explain_open_or_die(const char *pathname, int flags, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>Given a pathname for a file, open() returns a file descriptor, a small, non‐negative integer for use in subsequent system calls (<a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), etc.). The file descriptor returned by a successful call will be the lowest‐numbered file descriptor not currently open for the process. See <i><a href="/docs/linux/man/2-open/">open</a></i>(2) for more information.</p> <h2>RETURN VALUE</h2>
<p>On success, the new file descriptor is returned.</p>
<p>On error, a description of the error is obtained via <i>explain_open</i>(3), and printed on <i>stderr</i>. The process is the terminated via a call to the exit(EXIT_FAILURE) function.</p> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
