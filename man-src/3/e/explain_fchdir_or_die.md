---
title: "explain_fchdir_or_die(3)"
name: "explain_fchdir_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fchdir_or_die/"
description: "explain_fchdir_or_die – change directory and report errors"
---

<p>explain_fchdir_or_die – change directory and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplian/fchdir.h&gt;
void explain_fchdir_or_die(int fildes);</code></pre><h2>DESCRIPTION</h2>
<p>The explain_fchdir_or_die function is used to change directory via the <i><a href="/docs/linux/man/2-fchdir/">fchdir</a></i>(2) system call. On failure, it prints an error message on stderr via <i>explain_fchdir</i>(3), and exits.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_fchdir_or_die(fildes);</pre> <dl> 
<dt><i>fildes</i></dt> 
<dd>exactly as to be passed to the <i><a href="/docs/linux/man/2-fchdir/">fchdir</a></i>(2) system call.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fchdir/">fchdir</a></i>(3)</dt> 
<dd>change working directory</dd> 
<dt><i>explain_fchdir</i>(3)</dt> 
<dd>report <i><a href="/docs/linux/man/2-fchdir/">fchdir</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
