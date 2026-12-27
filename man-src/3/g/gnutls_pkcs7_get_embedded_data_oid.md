---
title: "gnutls_pkcs7_get_embedded_data_oid(3)"
name: "gnutls_pkcs7_get_embedded_data_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_get_embedded_data_oid/"
description: "gnutls_pkcs7_get_embedded_data_oid – API function"
---

<p>gnutls_pkcs7_get_embedded_data_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
const char * gnutls_pkcs7_get_embedded_data_oid(gnutls_pkcs7_t pkcs7);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>should contain a gnutls_pkcs7_t type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the OID of the data embedded in the signature of the PKCS7 structure. If no data are available then <b>NULL</b> will be returned. The returned value will be valid during the lifetime of the <i>pkcs7</i> structure.</p> <h2>RETURNS</h2>
<p>On success, a pointer to an OID string, <b>NULL</b> on error.</p> <h2>SINCE</h2>
<p>3.5.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
