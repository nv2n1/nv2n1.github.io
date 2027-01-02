---
title: "tlsrpt_errno_from_error_code(3)"
name: "tlsrpt_errno_from_error_code"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_errno_from_error_code/"
description: "tlsrpt_errno_from_error_code – returns the `errno` part of an errorcode"
---

<p>tlsrpt_errno_from_error_code – returns the `errno` part of an errorcode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_errno_from_error_code(int errorcode)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_errno_from_error_code function returns the errno part of an errorcode. In case of internal library errors from the TLSRPT_ERR_TLSRPT block the returned value will be a high number to avoid clashes with existing errno values. I.e. TLSRPT_ERR_TLSRPT_NESTEDPOLICY is 10731 instead of 10031 to avoid the errno part being decoded as EMLINK.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_errno_from_error_code function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_error_code_is_internal[3], man:tlsrpt_strerror[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
