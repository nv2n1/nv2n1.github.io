---
title: "EC_KEY_get_enc_flags(3)"
name: "ec_key_get_enc_flags"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_key_get_enc_flags/"
description: "EC_KEY_get_enc_flags, EC_KEY_set_enc_flags – Get and set flags for encoding EC_KEY structures"
---

<p>EC_KEY_get_enc_flags, EC_KEY_set_enc_flags – Get and set flags for encoding EC_KEY structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ec.h&gt;
 unsigned int EC_KEY_get_enc_flags(const EC_KEY *key);
 void EC_KEY_set_enc_flags(EC_KEY *eckey, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The format of the external representation of the public key written by <b>i2d_ECPrivateKey()</b> (such as whether it is stored in a compressed form or not) is described by the point_conversion_form. See <b>EC_GROUP_copy</b>(3) for a description of point_conversion_form.</p>
<p>When reading a private key encoded without an associated public key (e.g. if EC_PKEY_NO_PUBKEY has been used - see below), then <b>d2i_ECPrivateKey()</b> generates the missing public key automatically. Private keys encoded without parameters (e.g. if EC_PKEY_NO_PARAMETERS has been used - see below) cannot be loaded using <b>d2i_ECPrivateKey()</b>.</p>
<p>The functions <b>EC_KEY_get_enc_flags()</b> and <b>EC_KEY_set_enc_flags()</b> get and set the value of the encoding flags for the <b>key</b>. There are two encoding flags currently defined - EC_PKEY_NO_PARAMETERS and EC_PKEY_NO_PUBKEY. These flags define the behaviour of how the <b>key</b> is converted into ASN1 in a call to <b>i2d_ECPrivateKey()</b>. If EC_PKEY_NO_PARAMETERS is set then the public parameters for the curve are not encoded along with the private key. If EC_PKEY_NO_PUBKEY is set then the public key is not encoded along with the private key.</p> <h2>RETURN VALUES</h2>
<p><b>EC_KEY_get_enc_flags()</b> returns the value of the current encoding flags for the EC_KEY.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>EC_GROUP_new</b>(3), <b>EC_GROUP_copy</b>(3), <b>EC_POINT_new</b>(3), <b>EC_POINT_add</b>(3), <b>EC_GFp_simple_method</b>(3), <b>d2i_ECPKParameters</b>(3), <b>d2i_ECPrivateKey</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
