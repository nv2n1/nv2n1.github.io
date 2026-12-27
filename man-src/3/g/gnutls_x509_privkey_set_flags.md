---
title: "gnutls_x509_privkey_set_flags(3)"
name: "gnutls_x509_privkey_set_flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_set_flags/"
description: "gnutls_x509_privkey_set_flags – API function"
---

<p>gnutls_x509_privkey_set_flags – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_x509_privkey_set_flags(gnutls_x509_privkey_t key, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>A key of type <b>gnutls_x509_privkey_t</b></dd> 
<dt>unsigned int flags</dt> 
<dd>flags from the <b>gnutls_privkey_flags</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set flags for the specified private key, after it is generated. Currently this is useful for the <b>GNUTLS_PRIVKEY_FLAG_EXPORT_COMPAT</b> to allow exporting a &quot;provable&quot; private key in backwards compatible way.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
