---
title: "gnutls_certificate_set_ocsp_status_request_function2(3)"
name: "gnutls_certificate_set_ocsp_status_request_function2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_ocsp_status_request_function2/"
description: "gnutls_certificate_set_ocsp_status_request_function2 – API function"
---

<p>gnutls_certificate_set_ocsp_status_request_function2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_ocsp_status_request_function2(gnutls_certificate_credentials_t sc, unsigned idx, gnutls_status_request_ocsp_func ocsp_func, void * ptr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>unsigned idx</dt> 
<dd>is a certificate index as returned by <b>gnutls_certificate_set_key()</b> and friends</dd> 
<dt>gnutls_status_request_ocsp_func ocsp_func</dt> 
<dd>function pointer to OCSP status request callback.</dd> 
<dt>void * ptr</dt> 
<dd>opaque pointer passed to callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be used by server to register a callback to provide OCSP status requests that correspond to the indexed certificate chain from the client. The callback will be invoked if the client supplied a status-request OCSP extension.</p>
<p>The callback function prototype is:</p>
<p>typedef int (*gnutls_status_request_ocsp_func) (gnutls_session_t session, void *ptr, gnutls_datum_t *ocsp_response);</p>
<p>The callback will be invoked if the client requests an OCSP certificate status. The callback may return <b>GNUTLS_E_NO_CERTIFICATE_STATUS</b>, if there is no recent OCSP response. If the callback returns <b>GNUTLS_E_SUCCESS</b>, it is expected to have the <i>ocsp_response</i> field set with a valid (DER-encoded) OCSP response. The response must be a value allocated using <b>gnutls_malloc()</b>, and will be deinitialized by the caller.</p> <h2>NOTE</h2>
<p>the ability to set multiple OCSP responses per credential structure via the index <i>idx</i> was added in version 3.5.6. To keep backwards compatibility, it requires using <b>gnutls_certificate_set_flags()</b> with the <b>GNUTLS_CERTIFICATE_API_V2</b> flag to make the set certificate functions return an index usable by this function.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>SINCE</h2>
<p>3.5.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
