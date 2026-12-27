---
title: "gnutls_pkcs11_get_raw_issuer_by_subject_key_id(3)"
name: "gnutls_pkcs11_get_raw_issuer_by_subject_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_get_raw_issuer_by_subject_key_id/"
description: "gnutls_pkcs11_get_raw_issuer_by_subject_key_id – API function"
---

<p>gnutls_pkcs11_get_raw_issuer_by_subject_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_get_raw_issuer_by_subject_key_id(const char * url, const gnutls_datum_t * dn, const gnutls_datum_t * spki, gnutls_datum_t * issuer, gnutls_x509_crt_fmt_t fmt, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>A PKCS 11 url identifying a token</dd> 
<dt>const gnutls_datum_t * dn</dt> 
<dd>is the DN to search for (may be <b>NULL</b>)</dd> 
<dt>const gnutls_datum_t * spki</dt> 
<dd>is the subject key ID to search for</dd> 
<dt>gnutls_datum_t * issuer</dt> 
<dd>Will hold the issuer if any in an allocated buffer.</dd> 
<dt>gnutls_x509_crt_fmt_t fmt</dt> 
<dd>The format of the exported issuer.</dd> 
<dt>unsigned int flags</dt> 
<dd>Use zero or flags from <b>GNUTLS_PKCS11_OBJ_FLAG</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the certificate with the given DN and <i>spki</i> , if it is stored in the token. By default only marked as trusted issuers are returned. If any issuer should be returned specify <b>GNUTLS_PKCS11_OBJ_FLAG_RETRIEVE_ANY</b> in <i>flags</i> .</p>
<p>The name of the function includes issuer because it can be used to discover issuers of certificates.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
