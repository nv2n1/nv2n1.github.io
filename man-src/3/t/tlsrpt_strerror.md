---
title: "tlsrpt_strerror(3)"
name: "tlsrpt_strerror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_strerror/"
description: "tlsrpt_strerror – returns a static string describing the error"
---

<p>tlsrpt_strerror – returns a static string describing the error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
const char* tlsrpt_strerror(int errorcode)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_strerror function returns a static string describing the error. If the error is not an internal error (tlsrpt_error_code_is_internal returns 0 in that case), the text describes the C library function that gave an error and for C library functions that get called from different places within the TLSRPT library, the calling function is mentioned in the description. The actual error has to be retrieved from the C library via the strerror function or its altrnatives. The errno value to be passed into the strerror function must be extracted from the error code via the tlsrpt_errno_from_error_code function.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_strerror function returns a static string describing the error.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_error_code_is_internal[3], man:tlsrpt_errno_from_error_code[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
