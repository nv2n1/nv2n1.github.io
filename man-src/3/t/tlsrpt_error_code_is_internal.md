---
title: "tlsrpt_error_code_is_internal(3)"
name: "tlsrpt_error_code_is_internal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_error_code_is_internal/"
description: "tlsrpt_error_code_is_internal – returns if the error code is internal to the TLSRPT library"
---

<p>tlsrpt_error_code_is_internal – returns if the error code is internal to the TLSRPT library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_error_code_is_internal(int errorcode)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_error_code_is_internal function returns if the error code is internal to the TLSRPT library. tlsrpt_error_code_is_internal returns 1 if the error code describes an error internal to the TLSRPT library. tlsrpt_error_code_is_internal returns 0 if the error code is a composed error code combined of the C library function and the call site within the TLSRPT library and the errno value resulting from the failed call into the C library.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_error_code_is_internal function returns if the error code is internal to the TLSRPT library.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_strerror[3], man:tlsrpt_errno_from_error_code[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
