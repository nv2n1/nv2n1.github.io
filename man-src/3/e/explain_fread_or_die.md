---
title: "explain_fread_or_die(3)"
name: "explain_fread_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fread_or_die/"
description: "explain_fread_or_die – binary stream input and report errors"
---

<p>explain_fread_or_die – binary stream input and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fread.h&gt;
void explain_fread_or_die(void *ptr, size_t size, size_t nmemb, FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_fread_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_fread</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>size_t how_many = explain_fread_or_die(ptr, size, nmemb, fp);</pre> <dl> 
<dt><i>ptr</i></dt> 
<dd>The ptr, exactly as to be passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The size, exactly as to be passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>nmemb</i></dt> 
<dd>The nmemb, exactly as to be passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success, the number read or 0 on end‐of‐input. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fread/">fread</a></i>(3)</dt> 
<dd>binary stream input</dd> 
<dt><i>explain_fread</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
