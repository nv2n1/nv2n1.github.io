---
title: "tlsrpt_version(3)"
name: "tlsrpt_version"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_version/"
description: "tlsrpt_version – returns a static string describing the version of libtlsrpt"
---

<p>tlsrpt_version – returns a static string describing the version of libtlsrpt</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
const char* tlsrpt_version()</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_version function returns a static string describing the version of libtlsrpt.</p>
<p>The string consists of major version, minor version, patch level and optionally a tag describing a pre-release version.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_version function returns a static string describing the version of libtlsrpt.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_version_check[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
