---

title: "gnutls_x509_crt_set_ca_status(3)"
name: "gnutls_x509_crt_set_ca_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_ca_status/"
description: "gnutls_x509_crt_set_ca_status – API function"
---

<p>gnutls_x509_crt_set_ca_status – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_ca_status(gnutls_x509_crt_t crt, unsigned int ca);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>unsigned int ca</dt> 
<dd><a href="/docs/linux/man/1-true/">true</a>(1) or false(0). Depending on the Certificate authority status.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the basicConstraints certificate extension. Use <b>gnutls_x509_crt_set_basic_constraints()</b> if you want to control the pathLenConstraint field too.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
