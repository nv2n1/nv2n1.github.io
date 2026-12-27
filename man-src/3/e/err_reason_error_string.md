---
title: "ERR_reason_error_string(3)"
name: "err_reason_error_string"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_reason_error_string/"
description: "ERR_error_string, ERR_error_string_n, ERR_lib_error_string, ERR_func_error_string, ERR_reason_error_string – obtain human-readable error message"
---

<p>ERR_error_string, ERR_error_string_n, ERR_lib_error_string, ERR_func_error_string, ERR_reason_error_string – obtain human-readable error message</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 char *ERR_error_string(unsigned long e, char *buf);
 void ERR_error_string_n(unsigned long e, char *buf, size_t len);
 const char *ERR_lib_error_string(unsigned long e);
 const char *ERR_reason_error_string(unsigned long e);</code></pre><p>Deprecated in OpenSSL 3.0:</p><pre><code> const char *ERR_func_error_string(unsigned long e);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_error_string()</b> generates a human-readable string representing the error code <i>e</i>, and places it at <i>buf</i>. <i>buf</i> must be at least 256 bytes long. If <i>buf</i> is <b>NULL</b>, the error string is placed in a static buffer. Note that this function is not thread-safe and does no checks on the size of the buffer; use <b>ERR_error_string_n()</b> instead.</p>
<p><b>ERR_error_string_n()</b> is a variant of <b>ERR_error_string()</b> that writes at most <i>len</i> characters (including the terminating 0) and truncates the string if necessary. For <b>ERR_error_string_n()</b>, <i>buf</i> <b>MUST NOT</b> be NULL.</p>
<p>The string will have the following format:</p>

<pre> error:[error code]:[library name]::[reason string]
</pre>
<p><i>error code</i> is an 8 digit hexadecimal number, <i>library name</i> and <i>reason string</i> are ASCII text.</p>
<p><b>ERR_lib_error_string()</b> and <b>ERR_reason_error_string()</b> return the library name and reason string respectively.</p>
<p>If there is no text string registered for the given error code, the error string will contain the numeric code.</p>
<p><b>ERR_print_errors</b>(3) can be used to print all error codes currently in the queue.</p> <h2>RETURN VALUES</h2>
<p><b>ERR_error_string()</b> returns a pointer to a static buffer containing the string if <i>buf</i> <b>== NULL</b>, <i>buf</i> otherwise.</p>
<p><b>ERR_lib_error_string()</b> and <b>ERR_reason_error_string()</b> return the strings, and <b>NULL</b> if none is registered for the error code.</p>
<p><b>ERR_func_error_string()</b> returns NULL.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>ERR_print_errors</b>(3)</p> <h2>HISTORY</h2>
<p><b>ERR_func_error_string()</b> became deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
