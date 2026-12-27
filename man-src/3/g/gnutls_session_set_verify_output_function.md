---
title: "gnutls_session_set_verify_output_function(3)"
name: "gnutls_session_set_verify_output_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_set_verify_output_function/"
description: "gnutls_session_set_verify_output_function – API function"
---

<p>gnutls_session_set_verify_output_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_session_set_verify_output_function(gnutls_session_t session, gnutls_verify_output_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_x509_trust_list_t</b> type.</dd> 
<dt>gnutls_verify_output_function * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a callback to be called when the peer's certificate chain has to be verified and full path to the trusted root has to be printed.</p>
<p>The callback's function prototype is defined in `x509.h': int (*callback)( gnutls_x509_crt_t cert, gnutls_x509_crt_t issuer, gnutls_x509_crl_t crl, unsigned int verification_output);</p>
<p>If the callback function is provided then gnutls will call it, in the certificate verification procedure. To verify the certificate chain and print its path uptp the trusted root, functions such as <b>gnutls_certificate_verify_peers()</b>, <b>gnutls_x509_trust_list_verify_crt()</b>, and <b>gnutls_x509_trust_list_verify_crt2()</b> can be used. The callback is set in <b>_gnutls_verify_crt_status()</b> and <b>_gnutls_pkcs11_verify_crt_status()</b>.</p> <h2>SINCE</h2>
<p>3.7.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
