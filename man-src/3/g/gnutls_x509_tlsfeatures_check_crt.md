---
title: "gnutls_x509_tlsfeatures_check_crt(3)"
name: "gnutls_x509_tlsfeatures_check_crt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_tlsfeatures_check_crt/"
description: "gnutls_x509_tlsfeatures_check_crt – API function"
---

<p>gnutls_x509_tlsfeatures_check_crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_tlsfeatures_check_crt(gnutls_x509_tlsfeatures_t feat, gnutls_x509_crt_t cert);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_tlsfeatures_t feat</dt> 
<dd>a set of TLSFeatures</dd> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>the certificate to be checked</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check the provided certificate against the TLSFeatures set in <i>feat</i> using the RFC7633 p.4.2.2 rules. It will check whether the certificate contains the features in <i>feat</i> or a superset.</p> <h2>RETURNS</h2>
<p>non-zero if the provided certificate complies, and zero otherwise.</p> <h2>SINCE</h2>
<p>3.5.1</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
