---
title: "gnutls_hpke_derive_keypair(3)"
name: "gnutls_hpke_derive_keypair"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hpke_derive_keypair/"
description: "gnutls_hpke_derive_keypair – API function"
---

<p>gnutls_hpke_derive_keypair – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/hpke.h&gt;
int gnutls_hpke_derive_keypair(gnutls_hpke_kem_t kem, const gnutls_datum_t * ikm, gnutls_privkey_t privkey, gnutls_pubkey_t pubkey);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hpke_kem_t kem</dt> 
<dd>The KEM algorithm to use for key pair generation.</dd> 
<dt>const gnutls_datum_t * ikm</dt> 
<dd>A pointer to a gnutls_datum_t structure containing the input key material (IKM) to be used for key pair generation.</dd> 
<dt>gnutls_privkey_t privkey</dt> 
<dd>An initialized private key.</dd> 
<dt>gnutls_pubkey_t pubkey</dt> 
<dd>An initialized public key.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function derives a key pair (private key and public key) for the specified KEM algorithm from the provided input key material ( <i>ikm</i> ).</p>
<p> <br/> <i>ikm</i> is used as a seed for the key generation process, allowing for deterministic key pair generation if the same IKM is used. The function checks that the provided parameters are valid and that the KEM algorithm is supported.</p>
<p> <br/> <i>ikm</i> should be a non-empty byte string that serves as the seed for key pair generation.</p> <h2>RETURNS</h2>
<p>0 on success, or a negative error code on failure</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
