---
title: "tlsrpt_version_check(3)"
name: "tlsrpt_version_check"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_version_check/"
description: "tlsrpt_version_check – check whether the version of libtlsrpt is compatible with the calling program"
---

<p>tlsrpt_version_check – check whether the version of libtlsrpt is compatible with the calling program</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_version_check(int major, int minor, int patch)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_version_check function checks whether the version of libtlsrpt is compatible with the calling program.</p>
<p>A program compiled with libtlsrpt version a.b.c can call tlsrpt_version_check(a, b, c) to determine if the loaded library is compatible with the program.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_version function returns 1 when the library is compatible with the calling program and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_version_check[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
