---
title: "gnutls_pkcs7_get_crl_raw2(3)"
name: "gnutls_pkcs7_get_crl_raw2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_get_crl_raw2/"
description: "gnutls_pkcs7_get_crl_raw2 – API function"
---

<p>gnutls_pkcs7_get_crl_raw2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_get_crl_raw2(gnutls_pkcs7_t pkcs7, unsigned indx, gnutls_datum_t * crl);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>The pkcs7 type</dd> 
<dt>unsigned indx</dt> 
<dd>contains the index of the crl to extract</dd> 
<dt>gnutls_datum_t * crl</dt> 
<dd>will contain the contents of the CRL in an allocated buffer</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a DER encoded CRL of the PKCS7 or RFC2630 crl set.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. After the last crl has been read <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
