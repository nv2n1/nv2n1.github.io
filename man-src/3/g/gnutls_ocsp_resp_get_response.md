---

title: "gnutls_ocsp_resp_get_response(3)"
name: "gnutls_ocsp_resp_get_response"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_get_response/"
description: "gnutls_ocsp_resp_get_response – API function"
---

<p>gnutls_ocsp_resp_get_response – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_get_response(gnutls_ocsp_resp_const_t resp, gnutls_datum_t * response_type_oid, gnutls_datum_t * response);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>gnutls_datum_t * response_type_oid</dt> 
<dd>newly allocated output buffer with response type OID</dd> 
<dt>gnutls_datum_t * response</dt> 
<dd>newly allocated output buffer with DER encoded response</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the response type OID in and the response data from an OCSP response. Normally the <br/> <i>response_type_oid</i> is always &quot;1.3.6.1.5.5.7.48.1.1&quot; which means the <br/> <i>response</i> should be decoded as a Basic OCSP Response, but technically other response types could be used.</p>
<p>This function is typically only useful when you want to extract the response type OID of an response for diagnostic purposes. Otherwise <b>gnutls_ocsp_resp_import()</b> will decode the basic OCSP response part and the caller need not worry about that aspect.</p>
<p>Since 3.7.0 <i>response_type_oid</i> -&gt;size does not account for the terminating null byte.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
