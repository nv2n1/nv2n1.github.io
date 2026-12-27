---
title: "gnutls_privkey_get_spki(3)"
name: "gnutls_privkey_get_spki"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_get_spki/"
description: "gnutls_privkey_get_spki – API function"
---

<p>gnutls_privkey_get_spki – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_get_spki(gnutls_privkey_t privkey, gnutls_x509_spki_t spki, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t privkey</dt> 
<dd>a public key of type <b>gnutls_privkey_t</b></dd> 
<dt>gnutls_x509_spki_t spki</dt> 
<dd>a SubjectPublicKeyInfo structure of type <b>gnutls_privkey_spki_t</b></dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the public key information if available. The provided <i>spki</i> must be initialized.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
