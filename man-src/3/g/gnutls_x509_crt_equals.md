---
title: "gnutls_x509_crt_equals(3)"
name: "gnutls_x509_crt_equals"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_equals/"
description: "gnutls_x509_crt_equals – This function compares two gnutls_x509_crt_t certificates"
---

<p>gnutls_x509_crt_equals – This function compares two gnutls_x509_crt_t certificates</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_equals(gnutls_x509_crt_t cert1, gnutls_x509_crt_t cert2);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert1</dt> 
<dd>The first certificate</dd> 
<dt>gnutls_x509_crt_t cert2</dt> 
<dd>The second certificate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will compare two X.509 certificate structures.</p> <h2>RETURNS</h2>
<p>On equality non-zero is returned, otherwise zero.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
