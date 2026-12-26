---

title: "gnutls_ocsp_status_request_get(3)"
name: "gnutls_ocsp_status_request_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_status_request_get/"
description: "gnutls_ocsp_status_request_get – API function"
---

<p>gnutls_ocsp_status_request_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_ocsp_status_request_get(gnutls_session_t session, gnutls_datum_t * response);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t * response</dt> 
<dd>a <b>gnutls_datum_t</b> with DER encoded OCSP response</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the OCSP status response received from the TLS server. The <i>response</i> should be treated as constant. If no OCSP response is available then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
