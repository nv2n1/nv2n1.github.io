---

title: "gnutls_certificate_server_set_request(3)"
name: "gnutls_certificate_server_set_request"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_server_set_request/"
description: "gnutls_certificate_server_set_request – API function"
---

<p>gnutls_certificate_server_set_request – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_server_set_request(gnutls_session_t session, gnutls_certificate_request_t req);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_certificate_request_t req</dt> 
<dd>is one of GNUTLS_CERT_REQUEST, GNUTLS_CERT_REQUIRE, GNUTLS_CERT_IGNORE</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function specifies if we (in case of a server) are going to send a certificate request message to the client. If <i>req</i> is GNUTLS_CERT_REQUIRE then the server will return the <b>GNUTLS_E_NO_CERTIFICATE_FOUND</b> error if the peer does not provide a certificate. If you do not call this function then the client will not be asked to send a certificate. Invoking the function with <i>req</i> GNUTLS_CERT_IGNORE has the same effect.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
