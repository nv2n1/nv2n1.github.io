---
title: "gnutls_x509_dn_get_str(3)"
name: "gnutls_x509_dn_get_str"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_dn_get_str/"
description: "gnutls_x509_dn_get_str – API function"
---

<p>gnutls_x509_dn_get_str – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_dn_get_str(gnutls_x509_dn_t dn, gnutls_datum_t * str);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_dn_t dn</dt> 
<dd>a pointer to DN</dd> 
<dt>gnutls_datum_t * str</dt> 
<dd>a datum that will hold the name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will allocate buffer and copy the name in the provided DN. The name will be in the form &quot;C=xxxx,O=yyyy,CN=zzzz&quot; as described in RFC4514. The output string will be ASCII or UTF-8 encoded, depending on the certificate data.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
