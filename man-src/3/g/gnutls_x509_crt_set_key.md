---

title: "gnutls_x509_crt_set_key(3)"
name: "gnutls_x509_crt_set_key"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_key/"
description: "gnutls_x509_crt_set_key – API function"
---

<p>gnutls_x509_crt_set_key – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_key(gnutls_x509_crt_t crt, gnutls_x509_privkey_t key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>holds a private key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the public parameters from the given private key to the certificate.</p>
<p>To export the public key (i.e., the SubjectPublicKeyInfo part), check <b>gnutls_pubkey_import_x509()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
