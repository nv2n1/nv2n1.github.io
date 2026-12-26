---

title: "gnutls_certificate_set_verify_limits(3)"
name: "gnutls_certificate_set_verify_limits"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_verify_limits/"
description: "gnutls_certificate_set_verify_limits – API function"
---

<p>gnutls_certificate_set_verify_limits – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_verify_limits(gnutls_certificate_credentials_t res, unsigned int max_bits, unsigned int max_depth);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a gnutls_certificate_credentials type</dd> 
<dt>unsigned int max_bits</dt> 
<dd>is the number of bits of an acceptable certificate (default 8200)</dd> 
<dt>unsigned int max_depth</dt> 
<dd>is maximum depth of the verification of a certificate chain (default 5)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set some upper limits for the default verification function, <b>gnutls_certificate_verify_peers2()</b>, to avoid denial of service attacks. You can set them to zero to disable limits.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
