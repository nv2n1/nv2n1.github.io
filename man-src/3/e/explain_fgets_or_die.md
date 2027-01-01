---
title: "explain_fgets_or_die(3)"
name: "explain_fgets_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fgets_or_die/"
description: "explain_fgets_or_die – input of strings and report errors"
---

<p>explain_fgets_or_die – input of strings and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fgets.h&gt;
char *explain_fgets_or_die(char *data, int data_size, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_fgets_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_fgets</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_fgets_or_die(data, data_size, fp);</pre> <dl> 
<dt><i>data</i></dt> 
<dd>The data, exactly as to be passed to the <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The data_size, exactly as to be passed to the <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success; data when a line is read, or NULL on end‐of‐file. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3)</dt> 
<dd>input of strings</dd> 
<dt><i>explain_fgets</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
