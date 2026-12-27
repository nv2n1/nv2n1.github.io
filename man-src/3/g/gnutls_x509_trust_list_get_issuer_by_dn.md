---
title: "gnutls_x509_trust_list_get_issuer_by_dn(3)"
name: "gnutls_x509_trust_list_get_issuer_by_dn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_get_issuer_by_dn/"
description: "gnutls_x509_trust_list_get_issuer_by_dn – API function"
---

<p>gnutls_x509_trust_list_get_issuer_by_dn – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_get_issuer_by_dn(gnutls_x509_trust_list_t list, const gnutls_datum_t * dn, gnutls_x509_crt_t * issuer, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>const gnutls_datum_t * dn</dt> 
<dd>is the issuer's DN</dd> 
<dt>gnutls_x509_crt_t * issuer</dt> 
<dd>Will hold the issuer if any. Should be deallocated after use.</dd> 
<dt>unsigned int flags</dt> 
<dd>Use zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will find the issuer with the given name, and return a copy of the issuer, which must be freed using <b>gnutls_x509_crt_deinit()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
