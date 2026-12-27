---
title: "gnutls_x509_crq_get_signature_algorithm(3)"
name: "gnutls_x509_crq_get_signature_algorithm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_signature_algorithm/"
description: "gnutls_x509_crq_get_signature_algorithm – API function"
---

<p>gnutls_x509_crq_get_signature_algorithm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_signature_algorithm(gnutls_x509_crq_t crq);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_cr_t</b> type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a value of the <b>gnutls_sign_algorithm_t</b> enumeration that is the signature algorithm that has been used to sign this certificate request.</p>
<p>Since 3.6.0 this function never returns a negative error code. Error cases and unknown/unsupported signature algorithms are mapped to <b>GNUTLS_SIGN_UNKNOWN</b>.</p> <h2>RETURNS</h2>
<p>a <b>gnutls_sign_algorithm_t</b> value</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
