---
title: "ERR_FATAL_ERROR(3)"
name: "err_fatal_error"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_fatal_error/"
description: "ERR_GET_LIB, ERR_GET_REASON, ERR_FATAL_ERROR – get information from error codes"
---

<p>ERR_GET_LIB, ERR_GET_REASON, ERR_FATAL_ERROR – get information from error codes</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 int ERR_GET_LIB(unsigned long e);
 int ERR_GET_REASON(unsigned long e);
 int ERR_FATAL_ERROR(unsigned long e);</code></pre><h2>DESCRIPTION</h2>
<p>The error code returned by <b>ERR_get_error()</b> consists of a library number and reason code. <b>ERR_GET_LIB()</b> and <b>ERR_GET_REASON()</b> can be used to extract these.</p>
<p><b>ERR_FATAL_ERROR()</b> indicates whether a given error code is a fatal error.</p>
<p>The library number describes where the error occurred, the reason code is the information about what went wrong.</p>
<p>Each sub-library of OpenSSL has a unique library number; the reason code is unique within each sub-library. Note that different libraries may use the same value to signal different reasons.</p>
<p><b>ERR_R_...</b> reason codes such as <b>ERR_R_MALLOC_FAILURE</b> are globally unique. However, when checking for sub-library specific reason codes, be sure to also compare the library number.</p>
<p><b>ERR_GET_LIB()</b>, <b>ERR_GET_REASON()</b>, and <b>ERR_FATAL_ERROR()</b> are macros.</p> <h2>RETURN VALUES</h2>
<p>The library number, reason code, and whether the error is fatal, respectively. Starting with OpenSSL 3.0.0, the function code is always set to zero.</p> <h2>NOTES</h2>
<p>Applications should not make control flow decisions based on specific error codes. Error codes are subject to change at any time (even in patch releases of OpenSSL). A particular error code can only be considered meaningful for control flow decisions if it is explicitly documented as such. New failure codes may still appear at any time.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>HISTORY</h2>
<p><b>ERR_GET_LIB()</b> and <b>ERR_GET_REASON()</b> are available in all versions of OpenSSL.</p>
<p><b>ERR_GET_FUNC()</b> was removed in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
