---
title: "explain_acl_set_fd_or_die(3)"
name: "explain_acl_set_fd_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_acl_set_fd_or_die/"
description: "explain_acl_set_fd_or_die – set an ACL by file descriptor and report errors"
---

<p>explain_acl_set_fd_or_die – set an ACL by file descriptor and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/acl_set_fd.h&gt;
void explain_acl_set_fd_or_die(int fildes, acl_t acl);
int explain_acl_set_fd_on_error(int fildes, acl_t acl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_acl_set_fd_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_acl_set_fd</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_acl_set_fd_on_error</b> function is used to call the <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_acl_set_fd</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) system call.</dd> 
<dt><i>acl</i></dt> 
<dd>The acl, exactly as to be passed to the <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_acl_set_fd_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_acl_set_fd_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_acl_set_fd_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_acl_set_fd_or_die(fildes, acl);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3)</dt> 
<dd>set an ACL by file descriptor</dd> 
<dt><i>explain_acl_set_fd</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
