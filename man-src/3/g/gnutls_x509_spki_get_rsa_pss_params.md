---
title: "gnutls_x509_spki_get_rsa_pss_params(3)"
name: "gnutls_x509_spki_get_rsa_pss_params"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_spki_get_rsa_pss_params/"
description: "gnutls_x509_spki_get_rsa_pss_params – API function"
---

<p>gnutls_x509_spki_get_rsa_pss_params – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_spki_get_rsa_pss_params(gnutls_x509_spki_t spki, gnutls_digest_algorithm_t * dig, unsigned int * salt_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_spki_t spki</dt> 
<dd>the SubjectPublicKeyInfo structure</dd> 
<dt>gnutls_digest_algorithm_t * dig</dt> 
<dd>if non-NULL, it will hold the digest algorithm</dd> 
<dt>unsigned int * salt_size</dt> 
<dd>if non-NULL, it will hold the salt size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will get the public key algorithm parameters of RSA-PSS type.</p> <h2>RETURNS</h2>
<p>zero if the parameters are present or a negative value on error.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
