---
title: "gnutls_certificate_get_verify_flags(3)"
name: "gnutls_certificate_get_verify_flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_get_verify_flags/"
description: "gnutls_certificate_get_verify_flags – API function"
---

<p>gnutls_certificate_get_verify_flags – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned int gnutls_certificate_get_verify_flags(gnutls_certificate_credentials_t res);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a gnutls_certificate_credentials_t type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the verification flags set with <b>gnutls_certificate_set_verify_flags()</b>.</p> <h2>RETURNS</h2>
<p>The certificate verification flags used by <i>res</i> .</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
