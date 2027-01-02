---
title: "kcapi_set_verbosity(3)"
name: "kcapi_set_verbosity"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_set_verbosity/"
description: "kcapi_set_verbosity – set the verbosity level of the library"
---

<p>kcapi_set_verbosity – set the verbosity level of the library</p> <h2>SYNOPSIS</h2>
<pre><code>void kcapi_set_verbosity(enum kcapi_verbosity level);</code></pre><h2>ARGUMENTS</h2>
<p><i>level</i></p>
<p>[in] verbosity level:</p> <h2>LOG_ERR</h2>
<p>only log error messages (default)</p> <h2>LOG_WARN</h2>
<p>log warnings and error messages</p> <h2>LOG_VERBOSE</h2>
<p>log verbose messages, warnings and error messages</p> <h2>LOG_DEBUG</h2>
<p>log all details of library operation</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
