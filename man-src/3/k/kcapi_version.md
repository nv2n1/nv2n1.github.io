---
title: "kcapi_version(3)"
name: "kcapi_version"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_version/"
description: "kcapi_version – return machine-usable version number of kcapi library"
---

<p>kcapi_version – return machine-usable version number of kcapi library</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_version(void);</code></pre><h2>ARGUMENTS</h2>
<p><i>void</i></p>
<p>no arguments</p> <h2>DESCRIPTION</h2>
<p>The function returns a version number that is monotonic increasing for newer versions. The version numbers are multiples of 100. For example, version 1.2.3 is converted to 1020300 -- the last two digits are reserved for future use.</p>
<p>The result of this function can be used in comparing the version number in a calling program if version-specific calls need to be make.</p>
<p><i>return</i> Version number of kcapi library</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
