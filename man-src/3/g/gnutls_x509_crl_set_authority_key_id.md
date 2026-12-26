---

title: "gnutls_x509_crl_set_authority_key_id(3)"
name: "gnutls_x509_crl_set_authority_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_set_authority_key_id/"
description: "gnutls_x509_crl_set_authority_key_id – API function"
---

<p>gnutls_x509_crl_set_authority_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_set_authority_key_id(gnutls_x509_crl_t crl, const void * id, size_t id_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>a CRL of type <b>gnutls_x509_crl_t</b></dd> 
<dt>const void * id</dt> 
<dd>The key ID</dd> 
<dt>size_t id_size</dt> 
<dd>Holds the size of the serial field.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the CRL's authority key ID extension. Only the keyIdentifier field can be set with this function. This may be used by an authority that holds multiple private keys, to distinguish the used key.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.8.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
