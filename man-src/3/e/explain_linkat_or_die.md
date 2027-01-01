---
title: "explain_linkat_or_die(3)"
name: "explain_linkat_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_linkat_or_die/"
description: "explain_linkat_or_die – link a file relative to directory and report errors"
---

<p>explain_linkat_or_die – link a file relative to directory and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/linkat.h&gt;
void explain_linkat_or_die(int old_dirfd, const char *old_path, int new_fildes, const char *new_path, int flags);
int explain_linkat_on_error(int old_dirfd, const char *old_path, int new_fildes, const char *new_path, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_linkat_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_linkat</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_linkat_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_linkat</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>old_dirfd</i></dt> 
<dd>The old_dirfd, exactly as to be passed to the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</dd> 
<dt><i>old_path</i></dt> 
<dd>The old_path, exactly as to be passed to the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</dd> 
<dt><i>new_fildes</i></dt> 
<dd>The new_fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</dd> 
<dt><i>new_path</i></dt> 
<dd>The new_path, exactly as to be passed to the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The flags, exactly as to be passed to the <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_linkat_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_linkat_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_linkat_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_linkat_or_die(old_dirfd, old_path, new_fildes, new_path, flags);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2)</dt> 
<dd>create a file link relative to directory file descriptors</dd> 
<dt><i>explain_linkat</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
