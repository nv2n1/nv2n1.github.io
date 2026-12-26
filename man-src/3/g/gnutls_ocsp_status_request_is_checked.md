---

title: "gnutls_ocsp_status_request_is_checked(3)"
name: "gnutls_ocsp_status_request_is_checked"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_status_request_is_checked/"
description: "gnutls_ocsp_status_request_is_checked – API function"
---

<p>gnutls_ocsp_status_request_is_checked – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_ocsp_status_request_is_checked(gnutls_session_t session, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero or <b>GNUTLS_OCSP_SR_IS_AVAIL</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>When flags are zero this function returns non-zero if a valid OCSP status response was included in the TLS handshake. That is, an OCSP status response which is not too old, superseded or marks the certificate as revoked. It returns zero otherwise.</p>
<p>When the flag <b>GNUTLS_OCSP_SR_IS_AVAIL</b> is specified, the function returns non-zero if an OCSP status response was included in the handshake even if it was invalid. Otherwise, if no OCSP status response was included, it returns zero. The <b>GNUTLS_OCSP_SR_IS_AVAIL</b> flag was introduced in GnuTLS 3.4.0.</p>
<p>This is a helper function when needing to decide whether to perform an explicit OCSP validity check on the peer's certificate. Should be called after any of gnutls_certificate_verify_peers*() are called.</p>
<p>This function is always usable on client side, but on server side only under TLS 1.3, which is the first version of TLS that allows clients to send OCSP responses.</p> <h2>RETURNS</h2>
<p>Non-zero if the response was valid, or a zero if it wasn't sent, or sent and was invalid.</p> <h2>SINCE</h2>
<p>3.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
