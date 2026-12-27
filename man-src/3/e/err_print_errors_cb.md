---
title: "ERR_print_errors_cb(3)"
name: "err_print_errors_cb"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_print_errors_cb/"
description: "ERR_print_errors, ERR_print_errors_fp, ERR_print_errors_cb – print error messages"
---

<p>ERR_print_errors, ERR_print_errors_fp, ERR_print_errors_cb – print error messages</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 void ERR_print_errors(BIO *bp);
 void ERR_print_errors_fp(FILE *fp);
 void ERR_print_errors_cb(int (*cb)(const char *str, size_t len, void *u),
                          void *u);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_print_errors()</b> is a convenience function that prints the error strings for all errors that OpenSSL has recorded to <b>bp</b>, thus emptying the error queue.</p>
<p><b>ERR_print_errors_fp()</b> is the same, except that the output goes to a <b>FILE</b>.</p>
<p><b>ERR_print_errors_cb()</b> is the same, except that the callback function, <b>cb</b>, is called for each error line with the string, length, and userdata <b>u</b> as the callback parameters.</p>
<p>The error strings will have the following format:</p>

<pre> [pid]:error:[error code]:[library name]:[function name]:[reason string]:[filename]:[line]:[optional text message]
</pre>
<p><i>error code</i> is an 8 digit hexadecimal number. <i>library name</i>, <i>function name</i> and <i>reason string</i> are ASCII text, as is <i>optional</i> <i>text message</i> if one was set for the respective error code.</p>
<p>If there is no text string registered for the given error code, the error string will contain the numeric code.</p> <h2>RETURN VALUES</h2>
<p><b>ERR_print_errors()</b> and <b>ERR_print_errors_fp()</b> return no values.</p> <h2>SEE ALSO</h2>
<p><b>ERR_error_string</b>(3), <b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
