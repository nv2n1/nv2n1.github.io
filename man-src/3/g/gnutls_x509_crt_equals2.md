---
title: "gnutls_x509_crt_equals2(3)"
name: "gnutls_x509_crt_equals2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_equals2/"
description: "gnutls_x509_crt_equals2 – This function compares a gnutls_x509_crt_t cert with DER data"
---

<p>gnutls_x509_crt_equals2 – This function compares a gnutls_x509_crt_t cert with DER data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_equals2(gnutls_x509_crt_t cert1, const gnutls_datum_t * der);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert1</dt> 
<dd>The first certificate</dd> 
<dt>const gnutls_datum_t * der</dt> 
<dd>A DER encoded certificate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will compare an X.509 certificate structures, with DER encoded certificate data.</p> <h2>RETURNS</h2>
<p>On equality non-zero is returned, otherwise zero.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
