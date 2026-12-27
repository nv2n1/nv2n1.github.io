---
title: "EVP_PKEY_set_type_by_keymgmt(3)"
name: "evp_pkey_set_type_by_keymgmt"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_set_type_by_keymgmt/"
description: "EVP_PKEY_set_type, EVP_PKEY_set_type_str, EVP_PKEY_set_type_by_keymgmt – functions to change the EVP_PKEY type"
---

<p>EVP_PKEY_set_type, EVP_PKEY_set_type_str, EVP_PKEY_set_type_by_keymgmt – functions to change the EVP_PKEY type</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_set_type(EVP_PKEY *pkey, int type);
 int EVP_PKEY_set_type_str(EVP_PKEY *pkey, const char *str, int len);
 int EVP_PKEY_set_type_by_keymgmt(EVP_PKEY *pkey, EVP_KEYMGMT *keymgmt);</code></pre><h2>DESCRIPTION</h2>
<p>All the functions described here behave the same in so far that they clear all the previous key data and methods from <i>pkey</i>, and reset it to be of the type of key given by the different arguments. If <i>pkey</i> is NULL, these functions will still return the same return values as if it wasn't.</p>
<p><b>EVP_PKEY_set_type()</b> initialises <i>pkey</i> to contain an internal legacy key. It is an error if no legacy implementations could be found for <i>type</i>.</p>
<p><b>EVP_PKEY_set_type_str()</b> initialises <i>pkey</i> to contain an internal legacy key. It is an error if no legacy implementation could be found for <i>type</i>.</p>
<p>For both <b>EVP_PKEY_set_type()</b> and <b>EVP_PKEY_set_type_str()</b>, <i>pkey</i> gets a numeric type, which can be retrieved with <b>EVP_PKEY_get_id</b>(3). This numeric type is taken from the internal legacy implementation that was found, and is equal to or closely related to <i>type</i> in the case of <b>EVP_PKEY_set_type()</b>, or related to <i>str</i> in the case of <b>EVP_PKEY_set_type_str()</b>.</p>
<p><b>EVP_PKEY_set_type_by_keymgmt()</b> initialises <i>pkey</i> to contain an internal provider side key. When doing this, it associates <i>pkey</i> with <i>keymgmt</i>. For keys initialised like this, the numeric type retrieved with <b>EVP_PKEY_get_id</b>(3) will always be <b>EVP_PKEY_NONE</b>.</p> <h2>RETURN VALUES</h2>
<p>All functions described here return 1 if successful, or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_assign</b>(3), <b>EVP_PKEY_get_id</b>(3), <b>EVP_PKEY_get0_RSA</b>(3), <b>EVP_PKEY_copy_parameters</b>(3), <b>EVP_KEYMGMT</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
