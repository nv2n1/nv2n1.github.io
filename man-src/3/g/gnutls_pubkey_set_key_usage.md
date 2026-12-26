---

title: "gnutls_pubkey_set_key_usage(3)"
name: "gnutls_pubkey_set_key_usage"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_set_key_usage/"
description: "gnutls_pubkey_set_key_usage – API function"
---

<p>gnutls_pubkey_set_key_usage – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_set_key_usage(gnutls_pubkey_t key, unsigned int usage);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>unsigned int usage</dt> 
<dd>an ORed sequence of the GNUTLS_KEY_* elements.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the key usage flags of the public key. This is only useful if the key is to be exported to a certificate or certificate request.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
