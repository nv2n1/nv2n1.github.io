---
title: "ERR_get_next_error_library(3)"
name: "err_get_next_error_library"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_get_next_error_library/"
description: "ERR_load_strings, ERR_PACK, ERR_get_next_error_library – load arbitrary error strings"
---

<p>ERR_load_strings, ERR_PACK, ERR_get_next_error_library – load arbitrary error strings</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 int ERR_load_strings(int lib, ERR_STRING_DATA *str);
 int ERR_get_next_error_library(void);
 unsigned long ERR_PACK(int lib, int func, int reason);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_load_strings()</b> registers error strings for library number <b>lib</b>.</p>
<p><b>str</b> is an array of error string data:</p>

<pre> typedef struct ERR_string_data_st
 {
     unsigned long error;
     char *string;
 } ERR_STRING_DATA;
</pre>
<p>The error code is generated from the library number and a function and reason code: <b>error</b> = ERR_PACK(<b>lib</b>, <b>func</b>, <b>reason</b>). <b>ERR_PACK()</b> is a macro.</p>
<p>The last entry in the array is {0,0}.</p>
<p><b>ERR_get_next_error_library()</b> can be used to assign library numbers to user libraries at run time.</p> <h2>RETURN VALUES</h2>
<p><b>ERR_load_strings()</b> returns 1 for success and 0 for failure. <b>ERR_PACK()</b> returns the error code. <b>ERR_get_next_error_library()</b> returns zero on failure, otherwise a new library number.</p> <h2>SEE ALSO</h2>
<p><b>ERR_load_strings</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
