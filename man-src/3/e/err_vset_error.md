---
title: "ERR_vset_error(3)"
name: "err_vset_error"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_vset_error/"
description: "ERR_new, ERR_set_debug, ERR_set_error, ERR_vset_error – Error recording building blocks"
---

<p>ERR_new, ERR_set_debug, ERR_set_error, ERR_vset_error – Error recording building blocks</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 void ERR_new(void);
 void ERR_set_debug(const char *file, int line, const char *func);
 void ERR_set_error(int lib, int reason, const char *fmt, ...);
 void ERR_vset_error(int lib, int reason, const char *fmt, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described here are generally not used directly, but rather through macros such as <b>ERR_raise</b>(3). They can still be useful for anyone that wants to make their own macros.</p>
<p><b>ERR_new()</b> allocates a new slot in the thread's error queue.</p>
<p><b>ERR_set_debug()</b> sets the debug information related to the current error in the thread's error queue. The values that can be given are the filename <i>file</i>, line in the file <i>line</i> and the name of the function <i>func</i> where the error occurred. The names must be constant, this function will only save away the pointers, not copy the strings.</p>
<p><b>ERR_set_error()</b> sets the error information, which are the library number <i>lib</i> and the reason code <i>reason</i>, and additional data as a format string <i>fmt</i> and an arbitrary number of arguments. The additional data is processed with <b>BIO_snprintf</b>(3) to form the additional data string, which is allocated and store in the error record.</p>
<p><b>ERR_vset_error()</b> works like <b>ERR_set_error()</b>, but takes a <b>va_list</b> argument instead of a variable number of arguments.</p> <h2>RETURN VALUES</h2>
<p>ERR_new, ERR_set_debug, ERR_set_error and ERR_vset_error do not return any values.</p> <h2>NOTES</h2>
<p>The library number is unique to each unit that records errors. OpenSSL has a number of preallocated ones for its own uses, but others may allocate their own library number dynamically with <b>ERR_get_next_error_library</b>(3).</p>
<p>Reason codes are unique within each library, and may have an associated set of strings as a short description of the reason. For dynamically allocated library numbers, reason strings are recorded with <b>ERR_load_strings</b>(3).</p>
<p>Provider authors are supplied with core versions of these functions, see <b>provider-base</b>(7).</p> <h2>SEE ALSO</h2>
<p><b>ERR_raise</b>(3), <b>ERR_get_next_error_library</b>(3), <b>ERR_load_strings</b>(3), <b>BIO_snprintf</b>(3), <b>provider-base</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
