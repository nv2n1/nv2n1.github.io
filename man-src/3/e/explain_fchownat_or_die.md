---
title: "explain_fchownat_or_die(3)"
name: "explain_fchownat_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fchownat_or_die/"
description: "explain_fchownat_or_die – change ownership of a file relative to a directory and report errors"
---

<p>explain_fchownat_or_die – change ownership of a file relative to a directory and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fchownat.h&gt;
void explain_fchownat_or_die(int dirfd, const char *pathname, int owner, int group, int flags);
int explain_fchownat_on_error(int dirfd, const char *pathname, int owner, int group, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_fchownat_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_fchownat</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_fchownat_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_fchownat</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>dirfd</i></dt> 
<dd>The dirfd, exactly as to be passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>owner</i></dt> 
<dd>The owner, exactly as to be passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>group</i></dt> 
<dd>The group, exactly as to be passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The flags, exactly as to be passed to the <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_fchownat_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_fchownat_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_fchownat_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_fchownat_or_die(dirfd, pathname, owner, group, flags);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2)</dt> 
<dd>change ownership of a file relative to a directory</dd> 
<dt><i>explain_fchownat</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
