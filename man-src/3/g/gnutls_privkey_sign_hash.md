---

title: "gnutls_privkey_sign_hash(3)"
name: "gnutls_privkey_sign_hash"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_sign_hash/"
description: "gnutls_privkey_sign_hash – API function"
---

<p>gnutls_privkey_sign_hash – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_sign_hash(gnutls_privkey_t signer, gnutls_digest_algorithm_t hash_algo, unsigned int flags, const gnutls_datum_t * hash_data, gnutls_datum_t * signature);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t signer</dt> 
<dd>Holds the signer's key</dd> 
<dt>gnutls_digest_algorithm_t hash_algo</dt> 
<dd>The hash algorithm used</dd> 
<dt>unsigned int flags</dt> 
<dd>Zero or one of <b>gnutls_privkey_flags_t</b></dd> 
<dt>const gnutls_datum_t * hash_data</dt> 
<dd>holds the data to be signed</dd> 
<dt>gnutls_datum_t * signature</dt> 
<dd>will contain newly allocated signature</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will sign the given hashed data using a signature algorithm supported by the private key. Signature algorithms are always used together with a hash functions. Different hash functions may be used for the RSA algorithm, but only SHA-XXX for the DSA keys.</p>
<p>You may use <b>gnutls_pubkey_get_preferred_hash_algorithm()</b> to determine the hash algorithm.</p>
<p>The flags may be <b>GNUTLS_PRIVKEY_SIGN_FLAG_TLS1_RSA</b> or <b>GNUTLS_PRIVKEY_SIGN_FLAG_RSA_PSS</b>. In the former case this function will ignore <i>hash_algo</i> and perform a raw PKCS1 signature, and in the latter an RSA-PSS signature will be generated.</p>
<p>Note that, not all algorithm support signing already hashed data. When signing with Ed25519, <b>gnutls_privkey_sign_data()</b> should be used.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
