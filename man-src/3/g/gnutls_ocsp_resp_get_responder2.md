---
title: "gnutls_ocsp_resp_get_responder2(3)"
name: "gnutls_ocsp_resp_get_responder2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_get_responder2/"
description: "gnutls_ocsp_resp_get_responder2 – API function"
---

<p>gnutls_ocsp_resp_get_responder2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_get_responder2(gnutls_ocsp_resp_const_t resp, gnutls_datum_t * dn, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>gnutls_datum_t * dn</dt> 
<dd>newly allocated buffer with name</dd> 
<dt>unsigned flags</dt> 
<dd>zero or <b>GNUTLS_X509_DN_FLAG_COMPAT</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the name of the Basic OCSP Response in the provided buffer. The name will be in the form &quot;C=xxxx,O=yyyy,CN=zzzz&quot; as described in RFC2253. The output string will be ASCII or UTF-8 encoded, depending on the certificate data.</p>
<p>If the responder ID is not a name but a hash, this function will return zero and the <i>dn</i> elements will be set to <b>NULL</b>.</p>
<p>The caller needs to deallocate memory by calling <b>gnutls_free()</b> on <br/> <i>dn</i> -&gt;data.</p>
<p>When the flag <b>GNUTLS_X509_DN_FLAG_COMPAT</b> is specified, the output format will match the format output by previous to 3.5.6 versions of GnuTLS which was not not fully RFC4514-compliant.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned. When no data exist it will return <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
