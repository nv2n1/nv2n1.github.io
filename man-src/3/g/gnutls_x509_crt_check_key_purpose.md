---
title: "gnutls_x509_crt_check_key_purpose(3)"
name: "gnutls_x509_crt_check_key_purpose"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_check_key_purpose/"
description: "gnutls_x509_crt_check_key_purpose – API function"
---

<p>gnutls_x509_crt_check_key_purpose – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_check_key_purpose(gnutls_x509_crt_t cert, const char * purpose, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>const char * purpose</dt> 
<dd>a key purpose OID (e.g., <b>GNUTLS_KP_CODE_SIGNING</b>)</dd> 
<dt>unsigned flags</dt> 
<dd>zero or <b>GNUTLS_KP_FLAG_DISALLOW_ANY</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check whether the given certificate matches the provided key purpose. If <i>flags</i> contains <b>GNUTLS_KP_FLAG_ALLOW_ANY</b> then it a certificate marked for any purpose will not match.</p> <h2>RETURNS</h2>
<p>zero if the key purpose doesn't match, and non-zero otherwise.</p> <h2>SINCE</h2>
<p>3.5.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
