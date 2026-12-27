---
title: "gnutls_ocsp_resp_get_responder_raw_id(3)"
name: "gnutls_ocsp_resp_get_responder_raw_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_get_responder_raw_id/"
description: "gnutls_ocsp_resp_get_responder_raw_id – API function"
---

<p>gnutls_ocsp_resp_get_responder_raw_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_get_responder_raw_id(gnutls_ocsp_resp_const_t resp, unsigned type, gnutls_datum_t * raw);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>unsigned type</dt> 
<dd>should be <b>GNUTLS_OCSP_RESP_ID_KEY</b> or <b>GNUTLS_OCSP_RESP_ID_DN</b></dd> 
<dt>gnutls_datum_t * raw</dt> 
<dd>newly allocated buffer with the raw ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the raw key (or DN) ID of the Basic OCSP Response in the provided buffer. If the responder ID is not a key ID then this function will return <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b>.</p>
<p>The caller needs to deallocate memory by calling <b>gnutls_free()</b> on <br/> <i>dn</i> -&gt;data.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
