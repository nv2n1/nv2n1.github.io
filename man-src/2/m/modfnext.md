---
title: "modfnext(2)"
name: "modfnext"
section: "2"
letter: "m"
url: "/docs/linux/man/2-modfnext/"
description: "modnext – return the modid of the next kernel module"
---

<p><code>modnext</code> – return the modid of the next kernel module</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/module.h&gt;
int
modnext(int modid);
int
modfnext(int modid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>modnext</code>() system call returns the modid of the next kernel module (that is, the one after <var>modid</var>) or 0 if <var>modid</var> is the last module in the list.</p>
<p>If the <var>modid</var> value is 0, then <code>modnext</code>() will return the modid of the first module. The <code>modfnext</code>() system call must always be given a valid modid.</p> <h2>RETURN VALUES</h2>
<p>The <code>modnext</code>() system call returns the modid of the next module (see DESCRIPTION) or 0. If an error occurs, <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The only error set by <code>modnext</code>() is <code>ENOENT</code>, which is set when <var>modid</var> refers to a kernel module that does not exist (is not loaded).</p> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldnext(2), kldstat(2), kldsym(2), kldunload(2), modfind(2), modstat(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
