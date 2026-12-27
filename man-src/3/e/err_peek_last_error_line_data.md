---
title: "ERR_peek_last_error_line_data(3)"
name: "err_peek_last_error_line_data"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_peek_last_error_line_data/"
description: "ERR_get_error, ERR_peek_error, ERR_peek_last_error, ERR_get_error_line, ERR_peek_error_line, ERR_peek_last_error_line, ERR_peek_error_func, ERR_peek_last_error_func, ERR_peek_error_data, ERR_peek_last_error_data, ERR_get_error_all, ERR_peek_error_all, ERR_peek_last_error_all, ERR_get_error_line_data, ERR_peek_error_line_data, ERR_peek_last_error_line_data – obtain error code and data"
---

<p>ERR_get_error, ERR_peek_error, ERR_peek_last_error, ERR_get_error_line, ERR_peek_error_line, ERR_peek_last_error_line, ERR_peek_error_func, ERR_peek_last_error_func, ERR_peek_error_data, ERR_peek_last_error_data, ERR_get_error_all, ERR_peek_error_all, ERR_peek_last_error_all, ERR_get_error_line_data, ERR_peek_error_line_data, ERR_peek_last_error_line_data - obtain error code and data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 unsigned long ERR_get_error(void);
 unsigned long ERR_peek_error(void);
 unsigned long ERR_peek_last_error(void);
 unsigned long ERR_peek_error_line(const char **file, int *line);
 unsigned long ERR_peek_last_error_line(const char **file, int *line);
 unsigned long ERR_peek_error_func(const char **func);
 unsigned long ERR_peek_last_error_func(const char **func);
 unsigned long ERR_peek_error_data(const char **data, int *flags);
 unsigned long ERR_peek_last_error_data(const char **data, int *flags);
 unsigned long ERR_get_error_all(const char **file, int *line,
                                 const char **func,
                                 const char **data, int *flags);
 unsigned long ERR_peek_error_all(const char **file, int *line,
                                  const char **func,
                                  const char **data, int *flags);
 unsigned long ERR_peek_last_error_all(const char **file, int *line,
                                       const char *func,
                                       const char **data, int *flags);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> unsigned long ERR_get_error_line(const char **file, int *line);
 unsigned long ERR_get_error_line_data(const char **file, int *line,
                                       const char **data, int *flags);
 unsigned long ERR_peek_error_line_data(const char **file, int *line,
                                        const char **data, int *flags);
 unsigned long ERR_peek_last_error_line_data(const char **file, int *line,
                                             const char **data, int *flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_get_error()</b> returns the earliest error code from the thread's error queue and removes the entry. This function can be called repeatedly until there are no more error codes to return.</p>
<p><b>ERR_peek_error()</b> returns the earliest error code from the thread's error queue without modifying it.</p>
<p><b>ERR_peek_last_error()</b> returns the latest error code from the thread's error queue without modifying it.</p>
<p>See <b>ERR_GET_LIB</b>(3) for obtaining further specific information such as the reason of the error, and <b>ERR_error_string</b>(3) for human-readable error messages.</p>
<p><b>ERR_get_error_all()</b> is the same as <b>ERR_get_error()</b>, but on success it additionally stores the filename, line number and function where the error occurred in *<i>file</i>, *<i>line</i> and *<i>func</i>, and also extra text and flags in *<i>data</i>, *<i>flags</i>. If any of those parameters are NULL, it will not be changed. An unset filename is indicated as &quot;&quot;, i.e. an empty string. An unset line number is indicated as 0. An unset function name is indicated as &quot;&quot;, i.e. an empty string.</p>
<p>A pointer returned this way by these functions and the ones below is valid until the respective entry is overwritten in the error queue.</p>
<p><b>ERR_peek_error_line()</b> and <b>ERR_peek_last_error_line()</b> are the same as <b>ERR_peek_error()</b> and <b>ERR_peek_last_error()</b>, but on success they additionally store the filename and line number where the error occurred in *<i>file</i> and *<i>line</i>, as far as they are not NULL. An unset filename is indicated as &quot;&quot;, i.e., an empty string. An unset line number is indicated as 0.</p>
<p><b>ERR_peek_error_func()</b> and <b>ERR_peek_last_error_func()</b> are the same as <b>ERR_peek_error()</b> and <b>ERR_peek_last_error()</b>, but on success they additionally store the name of the function where the error occurred in *<i>func</i>, unless it is NULL. An unset function name is indicated as &quot;&quot;.</p>
<p><b>ERR_peek_error_data()</b> and <b>ERR_peek_last_error_data()</b> are the same as <b>ERR_peek_error()</b> and <b>ERR_peek_last_error()</b>, but on success they additionally store additional data and flags associated with the error code in *<i>data</i> and *<i>flags</i>, as far as they are not NULL. Unset data is indicated as &quot;&quot;. In this case the value given for the flag is irrelevant (and equals 0). *<i>data</i> contains a string if *<i>flags</i>&amp;<b>ERR_TXT_STRING</b> is true.</p>
<p><b>ERR_peek_error_all()</b> and <b>ERR_peek_last_error_all()</b> are combinations of all of the above.</p>
<p><b>ERR_get_error_line()</b>, <b>ERR_get_error_line_data()</b>, <b>ERR_peek_error_line_data()</b> and <b>ERR_peek_last_error_line_data()</b> are older variants of <b>ERR_get_error_all()</b>, <b>ERR_peek_error_all()</b> and <b>ERR_peek_last_error_all()</b>, and may give confusing results. They should no longer be used and are therefore deprecated.</p>
<p>An application <b>MUST NOT</b> free the *<i>data</i> pointer (or any other pointers returned by these functions) with <b>OPENSSL_free()</b> as freeing is handled automatically by the error library.</p> <h2>RETURN VALUES</h2>
<p>The error code, or 0 if there is no error in the queue.</p> <h2>SEE ALSO</h2>
<p><b>ERR_error_string</b>(3), <b>ERR_GET_LIB</b>(3)</p> <h2>HISTORY</h2>
<p><b>ERR_peek_error_func()</b>, <b>ERR_peek_last_error_func()</b>, <b>ERR_peek_error_data()</b>, <b>ERR_peek_last_error_data()</b>, <b>ERR_peek_error_all()</b> and <b>ERR_peek_last_error_all()</b> were added in OpenSSL 3.0.</p>
<p><b>ERR_get_error_line()</b>, <b>ERR_get_error_line_data()</b>, <b>ERR_peek_error_line_data()</b> and <b>ERR_peek_last_error_line_data()</b> became deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
