---

title: "gnutls_pubkey_verify_hash2(3)"
name: "gnutls_pubkey_verify_hash2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_verify_hash2/"
description: "gnutls_pubkey_verify_hash2 – API function"
---

<p>gnutls_pubkey_verify_hash2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_verify_hash2(gnutls_pubkey_t key, gnutls_sign_algorithm_t algo, unsigned int flags, const gnutls_datum_t * hash, const gnutls_datum_t * signature);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>Holds the public key</dd> 
<dt>gnutls_sign_algorithm_t algo</dt> 
<dd>The signature algorithm used</dd> 
<dt>unsigned int flags</dt> 
<dd>Zero or an OR list of <b>gnutls_certificate_verify_flags</b></dd> 
<dt>const gnutls_datum_t * hash</dt> 
<dd>holds the hash digest to be verified</dd> 
<dt>const gnutls_datum_t * signature</dt> 
<dd>contains the signature</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify the given signed digest, using the parameters from the public key. Note that unlike <b>gnutls_privkey_sign_hash()</b>, this function accepts a signature algorithm instead of a digest algorithm. You can use <b>gnutls_pk_to_sign()</b> to get the appropriate value.</p> <h2>RETURNS</h2>
<p>In case of a verification failure <b>GNUTLS_E_PK_SIG_VERIFY_FAILED</b> is returned, and zero or positive code on success. For known to be insecure signatures this function will return <b>GNUTLS_E_INSUFFICIENT_SECURITY</b> unless the flag <b>GNUTLS_VERIFY_ALLOW_BROKEN</b> is specified.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
