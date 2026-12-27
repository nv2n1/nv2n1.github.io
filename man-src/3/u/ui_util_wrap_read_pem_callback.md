---
title: "UI_UTIL_wrap_read_pem_callback(3)"
name: "ui_util_wrap_read_pem_callback"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui_util_wrap_read_pem_callback/"
description: "UI_UTIL_read_pw_string, UI_UTIL_read_pw, UI_UTIL_wrap_read_pem_callback – user interface utilities"
---

<p>UI_UTIL_read_pw_string, UI_UTIL_read_pw, UI_UTIL_wrap_read_pem_callback – user interface utilities</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ui.h&gt;
 int UI_UTIL_read_pw_string(char *buf, int length, const char *prompt,
                            int verify);
 int UI_UTIL_read_pw(char *buf, char *buff, int size, const char *prompt,
                     int verify);
 UI_METHOD *UI_UTIL_wrap_read_pem_callback(pem_password_cb *cb, int rwflag);</code></pre><h2>DESCRIPTION</h2>
<p><b>UI_UTIL_read_pw_string()</b> asks for a passphrase, using <b>prompt</b> as a prompt, and stores it in <b>buf</b>. The maximum allowed size is given with <b>length</b>, including the terminating NUL byte. If <b>verify</b> is nonzero, the password will be verified as well.</p>
<p><b>UI_UTIL_read_pw()</b> does the same as <b>UI_UTIL_read_pw_string()</b>, the difference is that you can give it an external buffer <b>buff</b> for the verification passphrase.</p>
<p><b>UI_UTIL_wrap_read_pem_callback()</b> can be used to create a temporary <b>UI_METHOD</b> that wraps a given PEM password callback <b>cb</b>. <b>rwflag</b> is used to specify if this method will be used for passphrase entry without (0) or with (1) verification. When not used any more, the returned method should be freed with <b>UI_destroy_method()</b>.</p> <h2>NOTES</h2>
<p><b>UI_UTIL_read_pw_string()</b> and <b>UI_UTIL_read_pw()</b> use default <b>UI_METHOD</b>. See <b>UI_get_default_method</b>(3) and friends for more information.</p>
<p>The result from the <b>UI_METHOD</b> created by <b>UI_UTIL_wrap_read_pem_callback()</b> will generate password strings in the encoding that the given password callback generates. The default password prompting functions (apart from <b>UI_UTIL_read_pw_string()</b> and <b>UI_UTIL_read_pw()</b>, there is <b>PEM_def_callback()</b>, <b>EVP_read_pw_string()</b> and <b>EVP_read_pw_string_min()</b>) all use the default <b>UI_METHOD</b>.</p> <h2>RETURN VALUES</h2>
<p><b>UI_UTIL_read_pw_string()</b> and <b>UI_UTIL_read_pw()</b> return 0 on success or a negative value on error.</p>
<p><b>UI_UTIL_wrap_read_pem_callback()</b> returns a valid <b>UI_METHOD</b> structure or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>UI_get_default_method</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
