---
title: "gnutls_privkey_export_x509(3)"
name: "gnutls_privkey_export_x509"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_export_x509/"
description: "gnutls_privkey_export_x509 – API function"
---

<p>gnutls_privkey_export_x509 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_export_x509(gnutls_privkey_t pkey, gnutls_x509_privkey_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>gnutls_x509_privkey_t * key</dt> 
<dd>Location for the key to be exported.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts the given abstract private key to a <b>gnutls_x509_privkey_t</b> type. The abstract key must be of type <b>GNUTLS_PRIVKEY_X509</b>. The input <br/> <i>key</i> must not be initialized. The key returned in <i>key</i> should be deinitialized using <b>gnutls_x509_privkey_deinit()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
