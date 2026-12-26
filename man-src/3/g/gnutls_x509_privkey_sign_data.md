---

title: "gnutls_x509_privkey_sign_data(3)"
name: "gnutls_x509_privkey_sign_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_sign_data/"
description: "gnutls_x509_privkey_sign_data – API function"
---

<p>gnutls_x509_privkey_sign_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_sign_data(gnutls_x509_privkey_t key, gnutls_digest_algorithm_t digest, unsigned int flags, const gnutls_datum_t * data, void * signature, size_t * signature_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>a key</dd> 
<dt>gnutls_digest_algorithm_t digest</dt> 
<dd>should be a digest algorithm</dd> 
<dt>unsigned int flags</dt> 
<dd>should be 0 for now</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>holds the data to be signed</dd> 
<dt>void * signature</dt> 
<dd>will contain the signature</dd> 
<dt>size_t * signature_size</dt> 
<dd>holds the size of signature (and will be replaced by the new size)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will sign the given data using a signature algorithm supported by the private key. Signature algorithms are always used together with a hash functions. Different hash functions may be used for the RSA algorithm, but only SHA-1 for the DSA keys.</p>
<p>If the buffer provided is not long enough to hold the output, then * <i>signature_size</i> is updated and <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> will be returned.</p>
<p>Use <b>gnutls_x509_crt_get_preferred_hash_algorithm()</b> to determine the hash algorithm.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
