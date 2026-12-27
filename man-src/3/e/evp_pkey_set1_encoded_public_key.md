---
title: "EVP_PKEY_set1_encoded_public_key(3)"
name: "evp_pkey_set1_encoded_public_key"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_set1_encoded_public_key/"
description: "EVP_PKEY_set1_encoded_public_key, EVP_PKEY_get1_encoded_public_key, EVP_PKEY_set1_tls_encodedpoint, EVP_PKEY_get1_tls_encodedpoint – functions to set and get public key data within an EVP_PKEY"
---

<p>EVP_PKEY_set1_encoded_public_key, EVP_PKEY_get1_encoded_public_key, EVP_PKEY_set1_tls_encodedpoint, EVP_PKEY_get1_tls_encodedpoint – functions to set and get public key data within an EVP_PKEY</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_set1_encoded_public_key(EVP_PKEY *pkey,
                                      const unsigned char *pub, size_t publen);
 size_t EVP_PKEY_get1_encoded_public_key(EVP_PKEY *pkey, unsigned char **ppub);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int EVP_PKEY_set1_tls_encodedpoint(EVP_PKEY *pkey,
                                    const unsigned char *pt, size_t ptlen);
 size_t EVP_PKEY_get1_tls_encodedpoint(EVP_PKEY *pkey, unsigned char **ppt);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_set1_encoded_public_key()</b> can be used to set the public key value within an existing EVP_PKEY object, which does not yet have either a public or private key assigned. For the built-in OpenSSL algorithms this currently only works for those that support key exchange or key encapsulation. Parameters are not set as part of this operation, so typically an application will create an EVP_PKEY first, set the parameters on it, and then call this function. For example setting the parameters might be done using <b>EVP_PKEY_copy_parameters</b>(3).</p>
<p>The format for the encoded public key will depend on the algorithm in use. For DH it should be encoded as a positive integer in big-endian form. For EC is should be a point conforming to Sec. 2.3.4 of the SECG SEC 1 (&quot;Elliptic Curve Cryptography&quot;) standard. For <b>X25519</b> and <b>X448</b> it should be encoded in the format defined by RFC7748. For <b>ML-KEM-512</b>, <b>ML-KEM-768</b> and <b>ML-KEM-1024</b>, this is the public key format defined in <b>FIPS 203</b> (the 12-bit per-coefficient encoded public <i>t</i> vector and 32-byte matrix seed <i>rho</i>).</p>
<p>The key to be updated is supplied in <b>pkey</b>. The buffer containing the encoded key is pointed to be <b>pub</b>. The length of the buffer is supplied in <b>publen</b>.</p>
<p><b>EVP_PKEY_get1_encoded_public_key()</b> does the equivalent operation except that the encoded public key is returned to the application. The key containing the public key data is supplied in <b>pkey</b>. A buffer containing the encoded key will be allocated and stored in <b>*ppub</b>. The length of the encoded public key is returned by the function. The application is responsible for freeing the allocated buffer.</p>
<p>The macro <b>EVP_PKEY_set1_tls_encodedpoint()</b> is deprecated and simply calls <b>EVP_PKEY_set1_encoded_public_key()</b> with all the same arguments. New applications should use <b>EVP_PKEY_set1_encoded_public_key()</b> instead.</p>
<p>The macro <b>EVP_PKEY_get1_tls_encodedpoint()</b> is deprecated and simply calls <b>EVP_PKEY_get1_encoded_public_key()</b> with all the same arguments. New applications should use <b>EVP_PKEY_get1_encoded_public_key()</b> instead.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_set1_encoded_public_key()</b> returns 1 for success and 0 or a negative value for failure.</p>
<p><b>EVP_PKEY_get1_encoded_public_key()</b> returns the length of the encoded key or 0 for failure.</p> <h2>EXAMPLES</h2>
<p>See <b>EVP_PKEY_derive_init</b>(3) and <b>EVP_PKEY_derive</b>(3) for information about performing a key exchange operation.</p> <h3>Set up a peer's EVP_PKEY ready for a key exchange operation</h3>
<pre> #include &lt;openssl/evp.h&gt;
 int exchange(EVP_PKEY *ourkey, unsigned char *peer_pub, size_t peer_pub_len)
 {
     EVP_PKEY *peerkey = EVP_PKEY_new();
     if (peerkey == NULL || EVP_PKEY_copy_parameters(peerkey, ourkey) &lt;= 0)
         return 0;
     if (EVP_PKEY_set1_encoded_public_key(peerkey, peer_pub,
                                          peer_pub_len) &lt;= 0)
         return 0;
     /* Do the key exchange here */
     EVP_PKEY_free(peerkey);
     return 1;
 }
</pre> <h3>Get an encoded public key to send to a peer</h3>
<pre> #include &lt;openssl/evp.h&gt;
 int get_encoded_pub_key(EVP_PKEY *ourkey)
 {
     unsigned char *pubkey;
     size_t pubkey_len;
    pubkey_len = EVP_PKEY_get1_encoded_public_key(ourkey, &amp;pubkey);
    if (pubkey_len == 0)
        return 0;
    /*
     * Send the encoded public key stored in the buffer at &quot;pubkey&quot; and of
     * length pubkey_len, to the peer.
     */
    OPENSSL_free(pubkey);
    return 1;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_new</b>(3), <b>EVP_PKEY_copy_parameters</b>(3), <b>EVP_PKEY_derive_init</b>(3), <b>EVP_PKEY_derive</b>(3), <b>EVP_PKEY-DH</b>(7), <b>EVP_PKEY-EC</b>(7), <b>EVP_PKEY-X25519</b>(7), <b>EVP_PKEY-X448</b>(7), <b>EVP_PKEY-ML-KEM-512</b>(7), <b>EVP_PKEY-ML-KEM-768</b>(7), <b>EVP_PKEY-ML-KEM-1024</b>(7).</p> <h2>HISTORY</h2>
<p><b>EVP_PKEY_set1_encoded_public_key()</b> and <b>EVP_PKEY_get1_encoded_public_key()</b> were added in OpenSSL 3.0.</p>
<p><b>EVP_PKEY_set1_tls_encodedpoint()</b> and <b>EVP_PKEY_get1_tls_encodedpoint()</b> were deprecated in OpenSSL 3.0.</p>
<p>Support for <b>ML-KEM</b> was added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
