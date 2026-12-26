---

title: "gnutls_pubkey_import(3)"
name: "gnutls_pubkey_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_import/"
description: "gnutls_pubkey_import – API function"
---

<p>gnutls_pubkey_import – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_import(gnutls_pubkey_t key, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>The public key.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The DER or PEM encoded certificate.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import the provided public key in a SubjectPublicKeyInfo X.509 structure to a native <b>gnutls_pubkey_t</b> type. The output will be stored in <i>key</i> . If the public key is PEM encoded it should have a header of &quot;PUBLIC KEY&quot;.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
