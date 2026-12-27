---
title: "gnutls_pkcs7_get_embedded_data(3)"
name: "gnutls_pkcs7_get_embedded_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_get_embedded_data/"
description: "gnutls_pkcs7_get_embedded_data – API function"
---

<p>gnutls_pkcs7_get_embedded_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_get_embedded_data(gnutls_pkcs7_t pkcs7, unsigned flags, gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>should contain a gnutls_pkcs7_t type</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero or <b>GNUTLS_PKCS7_EDATA_GET_RAW</b></dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>will hold the embedded data in the provided structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the data embedded in the signature of the PKCS7 structure. If no data are available then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p>
<p>The returned data must be de-allocated using <b>gnutls_free()</b>.</p>
<p>Note, that this function returns the exact same data that are authenticated. If the <b>GNUTLS_PKCS7_EDATA_GET_RAW</b> flag is provided, the returned data will be including the wrapping tag/value as they are encoded in the structure.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.8</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
