---
title: "gnutls_privkey_derive_secret(3)"
name: "gnutls_privkey_derive_secret"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_derive_secret/"
description: "gnutls_privkey_derive_secret – API function"
---

<p>gnutls_privkey_derive_secret – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_derive_secret(gnutls_privkey_t privkey, gnutls_pubkey_t pubkey, const gnutls_datum_t * nonce, gnutls_datum_t * secret, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t privkey</dt> 
<dd>a private key of type <b>gnutls_privkey_t</b></dd> 
<dt>gnutls_pubkey_t pubkey</dt> 
<dd>a public key of type <b>gnutls_pubkey_t</b></dd> 
<dt>const gnutls_datum_t * nonce</dt> 
<dd>an optional nonce value</dd> 
<dt>gnutls_datum_t * secret</dt> 
<dd>where shared secret will be stored</dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will calculate a shared secret from our <i>privkey</i> and peer's <i>pubkey</i> . The result will be stored in <i>secret</i> , whose data member should be freed after use using <b>gnutls_free()</b>. <i>privkey</i> and <br/> <i>pubkey</i> must be backed by the X.509 keys.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.8.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
