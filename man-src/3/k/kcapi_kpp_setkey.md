---
title: "kcapi_kpp_setkey(3)"
name: "kcapi_kpp_setkey"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_kpp_setkey/"
description: "kcapi_kpp_setkey – set the private key of the DH / ECDH operation"
---

<p>kcapi_kpp_setkey – set the private key of the DH / ECDH operation</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_kpp_setkey(struct kcapi_handle * handle, const uint8_t * key, uint32_t keylen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>key</i></p>
<p>[in] key buffer</p>
<p><i>keylen</i></p>
<p>[in] length of key buffer</p> <h2>DESCRIPTION</h2>
<p>With this function, the caller sets the key for subsequent DH / ECDH public key generation or shared secret generation operations.</p>
<p>If the key / keylen is zero, the kernel tries to generate the private key itself and retains it internally. This is useful if the DH / ECDH operation shall be performed on ephemeral keys where the caller is only interested in eventually obtain the shared secret.</p>
<p>After the caller provided the key, the caller may securely destroy the key as it is now maintained by the kernel.</p>
<p>Note, the key can only be set after the DH parameters or the ECC curve has been set.</p>
<p><i>return</i> in case of success a positive integer is returned that denominates the maximum output size of the cryptographic operation -- this value must be used as the size of the output buffer for one cryptographic operation); a negative errno-style error code if an error occurred -- the error -EOPNOTSUPP is returned in case a kernel-triggered private key generation is requested, but the underlying cipher implementation does not support this operation.</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
