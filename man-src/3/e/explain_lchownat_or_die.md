---
title: "explain_lchownat_or_die(3)"
name: "explain_lchownat_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_lchownat_or_die/"
description: "explain_lchownat_or_die – Execute lchownat(2) and report errors"
---

<p>explain_lchownat_or_die – Execute <i>lchownat</i>(2) and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/lchownat.h&gt;
void explain_lchownat_or_die(int fildes, const char *pathname, int uid, int gid);
int explain_lchownat_on_error(int fildes, const char *pathname, int uid, int gid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_lchownat_or_die</b> function is used to call the <i>lchownat</i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_lchownat</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_lchownat_on_error</b> function is used to call the <i>lchownat</i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_lchownat</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i>lchownat</i>(2) system call.</dd> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i>lchownat</i>(2) system call.</dd> 
<dt><i>uid</i></dt> 
<dd>The uid, exactly as to be passed to the <i>lchownat</i>(2) system call.</dd> 
<dt><i>gid</i></dt> 
<dd>The gid, exactly as to be passed to the <i>lchownat</i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_lchownat_or_die</b> function only returns on success, see <i>lchownat</i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_lchownat_on_error</b> function always returns the value return by the wrapped <i>lchownat</i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_lchownat_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_lchownat_or_die(fildes, pathname, uid, gid);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i>lchownat</i>(2)</dt> 
<dd>Execute <i>lchownat</i>(2)</dd> 
<dt><i>explain_lchownat</i>(3)</dt> 
<dd>explain <i>lchownat</i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2013 Peter Miller</p>
