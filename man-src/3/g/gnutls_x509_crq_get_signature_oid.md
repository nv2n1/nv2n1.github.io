---
title: "gnutls_x509_crq_get_signature_oid(3)"
name: "gnutls_x509_crq_get_signature_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_signature_oid/"
description: "gnutls_x509_crq_get_signature_oid – API function"
---

<p>gnutls_x509_crq_get_signature_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_signature_oid(gnutls_x509_crq_t crq, char * oid, size_t * oid_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>char * oid</dt> 
<dd>a pointer to a buffer to hold the OID (may be null)</dd> 
<dt>size_t * oid_size</dt> 
<dd>initially holds the size of <i>oid</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the OID of the signature algorithm that has been used to sign this certificate request. This function is useful in the case <b>gnutls_x509_crq_get_signature_algorithm()</b> returned <b>GNUTLS_SIGN_UNKNOWN</b>.</p> <h2>RETURNS</h2>
<p>zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
