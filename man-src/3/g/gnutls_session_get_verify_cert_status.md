---
title: "gnutls_session_get_verify_cert_status(3)"
name: "gnutls_session_get_verify_cert_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_get_verify_cert_status/"
description: "gnutls_session_get_verify_cert_status – API function"
---

<p>gnutls_session_get_verify_cert_status – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned int gnutls_session_get_verify_cert_status(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the status of the verification when initiated via auto-verification, i.e., by <b>gnutls_session_set_verify_cert2()</b> or <b>gnutls_session_set_verify_cert()</b>. If no certificate verification was occurred then the return value would be set to ((unsigned int)-1).</p>
<p>The certificate verification status is the same as in <b>gnutls_certificate_verify_peers()</b>.</p> <h2>RETURNS</h2>
<p>the certificate verification status.</p> <h2>SINCE</h2>
<p>3.4.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
