---
title: "ERR_add_error_mem_bio(3)"
name: "err_add_error_mem_bio"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_add_error_mem_bio/"
description: "ERR_raise, ERR_raise_data, ERR_put_error, ERR_add_error_data, ERR_add_error_vdata, ERR_add_error_txt, ERR_add_error_mem_bio – record an error"
---

<p>ERR_raise, ERR_raise_data, ERR_put_error, ERR_add_error_data, ERR_add_error_vdata, ERR_add_error_txt, ERR_add_error_mem_bio – record an error</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 void ERR_raise(int lib, int reason);
 void ERR_raise_data(int lib, int reason, const char *fmt, ...);
 void ERR_add_error_data(int num, ...);
 void ERR_add_error_vdata(int num, va_list arg);
 void ERR_add_error_txt(const char *sep, const char *txt);
 void ERR_add_error_mem_bio(const char *sep, BIO *bio);</code></pre><p>The following function has been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void ERR_put_error(int lib, int func, int reason, const char *file, int line);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_raise()</b> adds a new error to the thread's error queue. The error occurred in the library <b>lib</b> for the reason given by the <b>reason</b> code. Furthermore, the name of the file, the line, and name of the function where the error occurred is saved with the error record.</p>
<p><b>ERR_raise_data()</b> does the same thing as <b>ERR_raise()</b>, but also lets the caller specify additional information as a format string <b>fmt</b> and an arbitrary number of values, which are processed with <b>BIO_snprintf</b>(3).</p>
<p><b>ERR_put_error()</b> adds an error code to the thread's error queue. It signals that the error of reason code <b>reason</b> occurred in function <b>func</b> of library <b>lib</b>, in line number <b>line</b> of <b>file</b>. This function is usually called by a macro.</p>
<p><b>ERR_add_error_data()</b> associates the concatenation of its <b>num</b> string arguments as additional data with the error code added last. <b>ERR_add_error_vdata()</b> is similar except the argument is a <b>va_list</b>. Multiple calls to these functions append to the current top of the error queue. The total length of the string data per error is limited to 4096 characters.</p>
<p><b>ERR_add_error_txt()</b> appends the given text string as additional data to the last error queue entry, after inserting the optional separator string if it is not NULL and the top error entry does not yet have additional data. In case the separator is at the end of the text it is not appended to the data. The <b>sep</b> argument may be for instance &quot;\n&quot; to insert a line break when needed. If the associated data would become more than 4096 characters long (which is the limit given above) it is split over sufficiently many new copies of the last error queue entry.</p>
<p><b>ERR_add_error_mem_bio()</b> is the same as <b>ERR_add_error_txt()</b> except that the text string is taken from the given memory BIO. It appends '\0' to the BIO contents if not already NUL-terminated.</p>
<p><b>ERR_load_strings</b>(3) can be used to register error strings so that the application can a generate human-readable error messages for the error code.</p> <h3>Reporting errors</h3>
<p><i>OpenSSL library reports</i></p>
<p>Each OpenSSL sub-library has library code <b>ERR_LIB_XXX</b> and has its own set of reason codes <b>XXX_R_...</b>. These are both passed in combination to <b>ERR_raise()</b> and <b>ERR_raise_data()</b>, and the combination ultimately produces the correct error text for the reported error.</p>
<p>All these macros and the numbers they have as values are specific to OpenSSL's libraries. OpenSSL reason codes normally consist of textual error descriptions. For example, the function <b>ssl3_read_bytes()</b> reports a &quot;handshake failure&quot; as follows:</p>

<pre> ERR_raise(ERR_LIB_SSL, SSL_R_SSL_HANDSHAKE_FAILURE);
</pre>
<p>There are two exceptions:</p>
<dl> 
<dt><b>ERR_LIB_SYS</b></dt> 
<dd>This &quot;library code&quot; indicates that a system error is being reported. In this case, the reason code given to <b>ERR_raise()</b> and <b>ERR_raise_data()</b> <i>must</i> be <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).  <pre> ERR_raise(ERR_LIB_SYS, errno);
    </pre> </dd> 
<dt><b>ERR_R_XXX</b></dt> 
<dd>This set of error codes is considered global, and may be used in combination with any sub-library code.  <pre> ERR_raise(ERR_LIB_RSA, ERR_R_PASSED_INVALID_ARGUMENT);
    </pre> </dd>
</dl>
<p><i>Other pieces of software</i></p>
<p>Other pieces of software that may want to use OpenSSL's error reporting system, such as applications, must normally get their own numbers.</p>
<ul> <li>To get a &quot;library&quot; code, call <b>ERR_get_next_error_library</b>(3); this gives the calling code a dynamic number, usable for the duration of the process.</li> <li>Reason codes for each such &quot;library&quot; are determined or generated by the authors of that code. They must be numbers in the range 1 to 524287 (in other words, they must be nonzero unsigned 18 bit integers).</li>
</ul>
<p>The exceptions mentioned in &quot;OpenSSL library reports&quot; above are valid for other pieces of software, i.e. they may use <b>ERR_LIB_SYS</b> to report system errors:</p>

<pre> ERR_raise(ERR_LIB_SYS, errno);
</pre>
<p>... and they may use <b>ERR_R_XXX</b> macros together with their own &quot;library&quot; code.</p>

<pre> int app_lib_code = ERR_get_next_error_library();
 /* ... */
 ERR_raise(app_lib_code, ERR_R_PASSED_INVALID_ARGUMENT);
</pre> <h2>RETURN VALUES</h2>
<p><b>ERR_raise()</b>, <b>ERR_raise_data()</b>, <b>ERR_put_error()</b>, <b>ERR_add_error_data()</b>, <b>ERR_add_error_vdata()</b> <b>ERR_add_error_txt()</b>, and <b>ERR_add_error_mem_bio()</b> return no values.</p> <h2>NOTES</h2>
<p><b>ERR_raise()</b>, <b>ERR_raise()</b> and <b>ERR_put_error()</b> are implemented as macros.</p> <h2>SEE ALSO</h2>
<p><b>ERR_load_strings</b>(3), <b>ERR_get_next_error_library</b>(3)</p> <h2>HISTORY</h2>
<p>ERR_raise, ERR_raise_data, <b>ERR_add_error_txt()</b> and <b>ERR_add_error_mem_bio()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
