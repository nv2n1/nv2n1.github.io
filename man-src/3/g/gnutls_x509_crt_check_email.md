---
title: "gnutls_x509_crt_check_email(3)"
name: "gnutls_x509_crt_check_email"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_check_email/"
description: "gnutls_x509_crt_check_email – API function"
---

<p>gnutls_x509_crt_check_email – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_check_email(gnutls_x509_crt_t cert, const char * email, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain an gnutls_x509_crt_t type</dd> 
<dt>const char * email</dt> 
<dd>A null terminated string that contains an email address (RFC822)</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check if the given certificate's subject matches the given email address.</p> <h2>RETURNS</h2>
<p>non-zero for a successful match, and zero on failure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
