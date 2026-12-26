---

title: "gnutls_x509_crt_get_authority_key_id(3)"
name: "gnutls_x509_crt_get_authority_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_authority_key_id/"
description: "gnutls_x509_crt_get_authority_key_id – API function"
---

<p>gnutls_x509_crt_get_authority_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_authority_key_id(gnutls_x509_crt_t cert, void * id, size_t * id_size, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>void * id</dt> 
<dd>The place where the identifier will be copied</dd> 
<dt>size_t * id_size</dt> 
<dd>Holds the size of the id field.</dd> 
<dt>unsigned int * critical</dt> 
<dd>will be non-zero if the extension is marked as critical (may be null)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the X.509v3 certificate authority's key identifier. This is obtained by the X.509 Authority Key identifier extension field (2.5.29.35). Note that this function only returns the keyIdentifier field of the extension and <b>GNUTLS_E_X509_UNSUPPORTED_EXTENSION</b>, if the extension contains the name and serial number of the certificate. In that case <b>gnutls_x509_crt_get_authority_key_gn_serial()</b> may be used.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the extension is not present, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
