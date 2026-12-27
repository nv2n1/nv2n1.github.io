---
title: "gnutls_certificate_set_ocsp_status_request_file2(3)"
name: "gnutls_certificate_set_ocsp_status_request_file2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_ocsp_status_request_file2/"
description: "gnutls_certificate_set_ocsp_status_request_file2 – API function"
---

<p>gnutls_certificate_set_ocsp_status_request_file2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_ocsp_status_request_file2(gnutls_certificate_credentials_t sc, const char * response_file, unsigned idx, gnutls_x509_crt_fmt_t fmt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a credentials structure.</dd> 
<dt>const char * response_file</dt> 
<dd>a filename of the OCSP response</dd> 
<dt>unsigned idx</dt> 
<dd>is a certificate index as returned by <b>gnutls_certificate_set_key()</b> and friends</dd> 
<dt>gnutls_x509_crt_fmt_t fmt</dt> 
<dd>is PEM or DER</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function loads the OCSP responses to be sent to the peer for the certificate chain specified by <i>idx</i> . When <i>fmt</i> is set to PEM, multiple responses can be loaded.</p>
<p>This function must be called after setting any certificates, and cannot be used for certificates that are provided via a callback -- that is when <b>gnutls_certificate_set_retrieve_function()</b> is used. In that case consider using <b>gnutls_certificate_set_retrieve_function3()</b>.</p>
<p>This function can be called multiple times when multiple responses applicable to the certificate chain are available. If the response provided does not match any certificates present in the chain, the code <b>GNUTLS_E_OCSP_MISMATCH_WITH_CERTS</b> is returned. If the response is already expired at the time of loading the code <b>GNUTLS_E_EXPIRED</b> is returned.</p> <h2>RETURNS</h2>
<p>On success, the number of loaded responses is returned, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
