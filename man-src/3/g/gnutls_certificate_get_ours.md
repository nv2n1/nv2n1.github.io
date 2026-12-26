---

title: "gnutls_certificate_get_ours(3)"
name: "gnutls_certificate_get_ours"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_get_ours/"
description: "gnutls_certificate_get_ours – API function"
---

<p>gnutls_certificate_get_ours – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const gnutls_datum_t * gnutls_certificate_get_ours(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the certificate as sent to the peer in the last handshake. The certificate is in raw (DER) format. No certificate list is being returned. Only the first certificate.</p>
<p>This function returns the certificate that was sent in the current handshake. In subsequent resumed sessions this function will return <b>NULL</b>. That differs from <b>gnutls_certificate_get_peers()</b> which always returns the peer's certificate used in the original session.</p> <h2>RETURNS</h2>
<p>a pointer to a <b>gnutls_datum_t</b> containing our certificate, or <b>NULL</b> in case of an error or if no certificate was used.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
