---

title: "gnutls_certificate_set_ocsp_status_request_function(3)"
name: "gnutls_certificate_set_ocsp_status_request_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_ocsp_status_request_function/"
description: "gnutls_certificate_set_ocsp_status_request_function – API function"
---

<p>gnutls_certificate_set_ocsp_status_request_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_ocsp_status_request_function(gnutls_certificate_credentials_t sc, gnutls_status_request_ocsp_func ocsp_func, void * ptr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_status_request_ocsp_func ocsp_func</dt> 
<dd>function pointer to OCSP status request callback.</dd> 
<dt>void * ptr</dt> 
<dd>opaque pointer passed to callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be used by server to register a callback to handle OCSP status requests from the client. The callback will be invoked if the client supplied a status-request OCSP extension. The callback function prototype is:</p>
<p>typedef int (*gnutls_status_request_ocsp_func) (gnutls_session_t session, void *ptr, gnutls_datum_t *ocsp_response);</p>
<p>The callback will be invoked if the client requests an OCSP certificate status. The callback may return <b>GNUTLS_E_NO_CERTIFICATE_STATUS</b>, if there is no recent OCSP response. If the callback returns <b>GNUTLS_E_SUCCESS</b>, it is expected to have the <i>ocsp_response</i> field set with a valid (DER-encoded) OCSP response. The response must be a value allocated using <b>gnutls_malloc()</b>, and will be deinitialized by the caller.</p>
<p>It is possible to set a specific callback for each provided certificate using <b>gnutls_certificate_set_ocsp_status_request_function2()</b>.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
