---
title: "EVP_PKEY_get_ec_point_conv_form(3)"
name: "evp_pkey_get_ec_point_conv_form"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_get_ec_point_conv_form/"
description: "EVP_PKEY_get_field_type, EVP_PKEY_get_ec_point_conv_form – get field type or point conversion form of a key"
---

<p>EVP_PKEY_get_field_type, EVP_PKEY_get_ec_point_conv_form – get field type or point conversion form of a key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_get_field_type(const EVP_PKEY *pkey);
 int EVP_PKEY_get_ec_point_conv_form(const EVP_PKEY *pkey);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_get_field_type()</b> returns the field type NID of the <i>pkey</i>, if <i>pkey</i>'s key type supports it. The types currently supported by the built-in OpenSSL providers are either <b>NID_X9_62_prime_field</b> for prime curves or <b>NID_X9_62_characteristic_two_field</b> for binary curves; these values are defined in the <i>&lt;openssl/obj_mac.h&gt;</i> header file.</p>
<p><b>EVP_PKEY_get_ec_point_conv_form()</b> returns the point conversion format of the <i>pkey</i>, if <i>pkey</i>'s key type supports it.</p> <h2>NOTES</h2>
<p>Among the standard OpenSSL key types, this is only supported for EC and SM2 keys. Other providers may support this for additional key types.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_get_field_type()</b> returns the field type NID or 0 on error.</p>
<p><b>EVP_PKEY_get_ec_point_conv_form()</b> returns the point conversion format number (see <b>EC_GROUP_copy</b>(3)) or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>EC_GROUP_copy</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
