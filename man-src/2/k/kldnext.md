---
title: "kldnext(2)"
name: "kldnext"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldnext/"
description: "kldnext – return the fileid of the next kld file"
---

<p><code>kldnext</code> – return the fileid of the next kld file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldnext(int fileid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldnext</code>() system call returns the fileid of the next kld file (that is, the one after <var>fileid</var>) or 0 if <var>fileid</var> is the last file loaded. To get the fileid of the first kld file, pass <var>fileid</var> of 0 to <code>kldnext</code>().</p> <h2>RETURN VALUES</h2>
<p>The <code>kldnext</code>() system call returns the fileid of the next kld file or 0 if successful. Otherwise <code>kldnext</code>() returns the value -1 and sets the global variable <var>errno</var> to indicate the error.</p> <h2>ERRORS</h2>
<p>The only error set by <code>kldnext</code>() is <code>ENOENT</code>, which is set when <var>fileid</var> refers to a kld file that does not exist (is not loaded).</p> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldstat(2), kldsym(2), kldunload(2), modfind(2), modfnext(2), modnext(2), modstat(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
