---
title: "gnutls_x509_privkey_set_spki(3)"
name: "gnutls_x509_privkey_set_spki"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_set_spki/"
description: "gnutls_x509_privkey_set_spki – API function"
---

<p>gnutls_x509_privkey_set_spki – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_set_spki(gnutls_x509_privkey_t key, const gnutls_x509_spki_t spki, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>should contain a <b>gnutls_x509_privkey_t</b> type</dd> 
<dt>const gnutls_x509_spki_t spki</dt> 
<dd>a SubjectPublicKeyInfo structure of type <b>gnutls_x509_spki_t</b></dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the public key information of a private key. The provided <i>spki</i> must be initialized.</p> <h2>RETURNS</h2>
<p>Zero on success, or a negative error code on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
