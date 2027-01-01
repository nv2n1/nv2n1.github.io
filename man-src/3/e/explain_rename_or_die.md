---
title: "explain_rename_or_die(3)"
name: "explain_rename_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_rename_or_die/"
description: "explain_rename_or_die – change the name of a file and report errors"
---

<p>explain_rename_or_die – change the name of a file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/rename.h&gt;
void explain_rename_or_die(const char *oldpath, const char *newpath);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_rename_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_rename</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_rename_or_die(oldpath, newpath);</pre> <dl> 
<dt><i>oldpath</i></dt> 
<dd>The oldpath, exactly as to be passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt><i>newpath</i></dt> 
<dd>The newpath, exactly as to be passed to the <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-rename/">rename</a></i>(2)</dt> 
<dd>change the name or location of a file</dd> 
<dt><i>explain_rename</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
