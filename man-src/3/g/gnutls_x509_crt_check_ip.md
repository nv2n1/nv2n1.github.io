---
title: "gnutls_x509_crt_check_ip(3)"
name: "gnutls_x509_crt_check_ip"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_check_ip/"
description: "gnutls_x509_crt_check_ip – API function"
---

<p>gnutls_x509_crt_check_ip – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_check_ip(gnutls_x509_crt_t cert, const unsigned char * ip, unsigned int ip_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain an gnutls_x509_crt_t type</dd> 
<dt>const unsigned char * ip</dt> 
<dd>A pointer to the raw IP address</dd> 
<dt>unsigned int ip_size</dt> 
<dd>the number of bytes in ip (4 or 16)</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check if the IP allowed IP addresses in the certificate's subject alternative name match the provided IP address.</p> <h2>RETURNS</h2>
<p>non-zero for a successful match, and zero on failure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
