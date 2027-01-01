---
title: "explain_lchown_or_die(3)"
name: "explain_lchown_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_lchown_or_die/"
description: "explain_lchown_or_die – change ownership of a file and report errors"
---

<p>explain_lchown_or_die – change ownership of a file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/lchown.h&gt;
void explain_lchown_or_die(const char *pathname, int owner, int group);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_lchown_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_lchown</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_lchown_or_die(pathname, owner, group);</pre> <dl> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) system call.</dd> 
<dt><i>owner</i></dt> 
<dd>The owner, exactly as to be passed to the <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) system call.</dd> 
<dt><i>group</i></dt> 
<dd>The group, exactly as to be passed to the <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2)</dt> 
<dd>change ownership of a file</dd> 
<dt><i>explain_lchown</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
