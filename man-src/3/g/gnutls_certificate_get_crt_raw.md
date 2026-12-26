---

title: "gnutls_certificate_get_crt_raw(3)"
name: "gnutls_certificate_get_crt_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_get_crt_raw/"
description: "gnutls_certificate_get_crt_raw – API function"
---

<p>gnutls_certificate_get_crt_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_get_crt_raw(gnutls_certificate_credentials_t sc, unsigned idx1, unsigned idx2, gnutls_datum_t * cert);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>unsigned idx1</dt> 
<dd>the index of the certificate chain if multiple are present</dd> 
<dt>unsigned idx2</dt> 
<dd>the index of the certificate in the chain. Zero gives the server's certificate.</dd> 
<dt>gnutls_datum_t * cert</dt> 
<dd>Will hold the DER encoded certificate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the DER encoded certificate of the server or any other certificate on its certificate chain (based on <i>idx2</i> ). The returned data should be treated as constant and only accessible during the lifetime of <i>sc</i> . The <i>idx1</i> matches the value <b>gnutls_certificate_set_x509_key()</b> and friends functions.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. In case the indexes are out of bounds <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p> <h2>SINCE</h2>
<p>3.2.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
