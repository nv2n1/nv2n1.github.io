---

title: "gnutls_certificate_set_ocsp_status_request_file(3)"
name: "gnutls_certificate_set_ocsp_status_request_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_ocsp_status_request_file/"
description: "gnutls_certificate_set_ocsp_status_request_file – API function"
---

<p>gnutls_certificate_set_ocsp_status_request_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_ocsp_status_request_file(gnutls_certificate_credentials_t sc, const char * response_file, unsigned idx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a credentials structure.</dd> 
<dt>const char * response_file</dt> 
<dd>a filename of the OCSP response</dd> 
<dt>unsigned idx</dt> 
<dd>is a certificate index as returned by <b>gnutls_certificate_set_key()</b> and friends</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function loads the provided OCSP response. It will be sent to the client if requests an OCSP certificate status for the certificate chain specified by <i>idx</i> .</p> <h2>NOTE</h2>
<p>the ability to set multiple OCSP responses per credential structure via the index <i>idx</i> was added in version 3.5.6. To keep backwards compatibility, it requires using <b>gnutls_certificate_set_flags()</b> with the <b>GNUTLS_CERTIFICATE_API_V2</b> flag to make the set certificate functions return an index usable by this function.</p>
<p>This function can be called multiple times since GnuTLS 3.6.3 when multiple responses which apply to the chain are available. If the response provided does not match any certificates present in the chain, the code <b>GNUTLS_E_OCSP_MISMATCH_WITH_CERTS</b> is returned. To revert to the previous behavior set the flag <b>GNUTLS_CERTIFICATE_SKIP_OCSP_RESPONSE_CHECK</b> in the certificate credentials structure. In that case, only the end-certificate's OCSP response can be set. If the response is already expired at the time of loading the code <b>GNUTLS_E_EXPIRED</b> is returned.</p>
<p>To revert to the previous behavior of this function which does not return any errors, set the flag <b>GNUTLS_CERTIFICATE_SKIP_OCSP_RESPONSE_CHECK</b></p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
