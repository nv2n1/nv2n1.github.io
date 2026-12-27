---
title: "gnutls_x509_cidr_to_rfc5280(3)"
name: "gnutls_x509_cidr_to_rfc5280"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_cidr_to_rfc5280/"
description: "gnutls_x509_cidr_to_rfc5280 – API function"
---

<p>gnutls_x509_cidr_to_rfc5280 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_cidr_to_rfc5280(const char * cidr, gnutls_datum_t * cidr_rfc5280);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * cidr</dt> 
<dd>CIDR in RFC4632 format (IP/prefix), null-terminated</dd> 
<dt>gnutls_datum_t * cidr_rfc5280</dt> 
<dd>CIDR range converted to RFC5280 format</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert text CIDR range with prefix (such as '10.0.0.0/8') to RFC5280 (IP address in network byte order followed by its network mask). Works for both IPv4 and IPv6.</p>
<p>The resulting object is directly usable for IP name constraints usage, for example in functions <b>gnutls_x509_name_constraints_add_permitted</b> or <b>gnutls_x509_name_constraints_add_excluded</b>.</p>
<p>The data in datum needs to be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.5.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
