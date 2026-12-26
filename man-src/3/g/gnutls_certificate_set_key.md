---

title: "gnutls_certificate_set_key(3)"
name: "gnutls_certificate_set_key"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_key/"
description: "gnutls_certificate_set_key – API function"
---

<p>gnutls_certificate_set_key – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_certificate_set_key(gnutls_certificate_credentials_t res, const char ** names, int names_size, gnutls_pcert_st * pcert_list, int pcert_list_size, gnutls_privkey_t key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const char ** names</dt> 
<dd>is an array of DNS names belonging to the public-key (NULL if none)</dd> 
<dt>int names_size</dt> 
<dd>holds the size of the names list</dd> 
<dt>gnutls_pcert_st * pcert_list</dt> 
<dd>contains a certificate list (chain) or raw public-key</dd> 
<dt>int pcert_list_size</dt> 
<dd>holds the size of the certificate list</dd> 
<dt>gnutls_privkey_t key</dt> 
<dd>is a <b>gnutls_privkey_t</b> key corresponding to the first public-key in pcert_list</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a public/private key pair in the gnutls_certificate_credentials_t type. The given public key may be encapsulated in a certificate or can be given as a raw key. This function may be called more than once, in case multiple key pairs exist for the server. For clients that want to send more than their own end- entity certificate (e.g., also an intermediate CA cert), the full certificate chain must be provided in <i>pcert_list</i> .</p>
<p>Note that the <i>key</i> will become part of the credentials structure and must not be deallocated. It will be automatically deallocated when the <i>res</i> structure is deinitialized.</p>
<p>If this function fails, the <i>res</i> structure is at an undefined state and it must not be reused to load other keys or certificates.</p>
<p>Note that, this function by default returns zero on success and a negative value on error. Since 3.5.6, when the flag <b>GNUTLS_CERTIFICATE_API_V2</b> is set using <b>gnutls_certificate_set_flags()</b> it returns an index (greater or equal to zero). That index can be used for other functions to refer to the added key-pair.</p>
<p>Since GnuTLS 3.6.6 this function also handles raw public keys.</p> <h2>RETURNS</h2>
<p>On success this functions returns zero, and otherwise a negative value on error (see above for modifying that behavior).</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
