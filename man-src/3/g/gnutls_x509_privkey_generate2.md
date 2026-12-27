---
title: "gnutls_x509_privkey_generate2(3)"
name: "gnutls_x509_privkey_generate2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_generate2/"
description: "gnutls_x509_privkey_generate2 – API function"
---

<p>gnutls_x509_privkey_generate2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_generate2(gnutls_x509_privkey_t key, gnutls_pk_algorithm_t algo, unsigned int bits, unsigned int flags, const gnutls_keygen_data_st * data, unsigned data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>a key</dd> 
<dt>gnutls_pk_algorithm_t algo</dt> 
<dd>is one of the algorithms in <b>gnutls_pk_algorithm_t</b>.</dd> 
<dt>unsigned int bits</dt> 
<dd>the size of the modulus</dd> 
<dt>unsigned int flags</dt> 
<dd>Must be zero or flags from <b>gnutls_privkey_flags_t</b>.</dd> 
<dt>const gnutls_keygen_data_st * data</dt> 
<dd>Allow specifying <b>gnutls_keygen_data_st</b> types such as the seed to be used.</dd> 
<dt>unsigned data_size</dt> 
<dd>The number of <i>data</i> available.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will generate a random private key. Note that this function must be called on an initialized private key.</p>
<p>The flag <b>GNUTLS_PRIVKEY_FLAG_PROVABLE</b> instructs the key generation process to use algorithms like Shawe-Taylor (from FIPS PUB186-4) which generate provable parameters out of a seed for RSA and DSA keys. On DSA keys the PQG parameters are generated using the seed, while on RSA the two primes. To specify an explicit seed (by default a random seed is used), use the <i>data</i> with a <b>GNUTLS_KEYGEN_SEED</b> type.</p>
<p>Note that when generating an elliptic curve key, the curve can be substituted in the place of the bits parameter using the <b>GNUTLS_CURVE_TO_BITS()</b> macro.</p>
<p>To export the generated keys in memory or in files it is recommended to use the PKCS<b>8</b> form as it can handle all key types, and can store additional parameters such as the seed, in case of provable RSA or DSA keys. Generated keys can be exported in memory using <b>gnutls_privkey_export_x509()</b>, and then with <b>gnutls_x509_privkey_export2_pkcs8()</b>.</p>
<p>If key generation is part of your application, avoid setting the number of bits directly, and instead use <b>gnutls_sec_param_to_pk_bits()</b>. That way the generated keys will adapt to the security levels of the underlying GnuTLS library.</p>
<p>See also <b>gnutls_privkey_generate2()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
