---
title: "gnutls_pkcs7_sign(3)"
name: "gnutls_pkcs7_sign"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_sign/"
description: "gnutls_pkcs7_sign – API function"
---

<p>gnutls_pkcs7_sign – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_sign(gnutls_pkcs7_t pkcs7, gnutls_x509_crt_t signer, gnutls_privkey_t signer_key, const gnutls_datum_t * data, gnutls_pkcs7_attrs_t signed_attrs, gnutls_pkcs7_attrs_t unsigned_attrs, gnutls_digest_algorithm_t dig, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>should contain a <b>gnutls_pkcs7_t</b> type</dd> 
<dt>gnutls_x509_crt_t signer</dt> 
<dd>the certificate to sign the structure</dd> 
<dt>gnutls_privkey_t signer_key</dt> 
<dd>the key to sign the structure</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The data to be signed or <b>NULL</b> if the data are already embedded</dd> 
<dt>gnutls_pkcs7_attrs_t signed_attrs</dt> 
<dd>Any additional attributes to be included in the signed ones (or <b>NULL</b>)</dd> 
<dt>gnutls_pkcs7_attrs_t unsigned_attrs</dt> 
<dd>Any additional attributes to be included in the unsigned ones (or <b>NULL</b>)</dd> 
<dt>gnutls_digest_algorithm_t dig</dt> 
<dd>The digest algorithm to use for signing</dd> 
<dt>unsigned flags</dt> 
<dd>Should be zero or one of <b>GNUTLS_PKCS7</b> flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add a signature in the provided PKCS <b>7</b> structure for the provided data. Multiple signatures can be made with different signers.</p>
<p>The available flags are: <b>GNUTLS_PKCS7_EMBED_DATA</b>, <b>GNUTLS_PKCS7_INCLUDE_TIME</b>, <b>GNUTLS_PKCS7_INCLUDE_CERT</b>, and <b>GNUTLS_PKCS7_WRITE_SPKI</b>. They are explained in the <b>gnutls_pkcs7_sign_flags</b> definition.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
