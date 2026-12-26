---

title: "gnutls_certificate_get_peers(3)"
name: "gnutls_certificate_get_peers"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_get_peers/"
description: "gnutls_certificate_get_peers – API function"
---

<p>gnutls_certificate_get_peers – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const gnutls_datum_t * gnutls_certificate_get_peers(gnutls_session_t session, unsigned int * list_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>unsigned int * list_size</dt> 
<dd>is the length of the certificate list (may be <b>NULL</b>)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the peer's raw certificate (chain) as sent by the peer. These certificates are in raw format (DER encoded for X.509). In case of a X.509 then a certificate list may be present. The list is provided as sent by the server; the server must send as first certificate in the list its own certificate, following the issuer's certificate, then the issuer's issuer etc. However, there are servers which violate this principle and thus on certain occasions this may be an unsorted list.</p>
<p>In resumed sessions, this function will return the peer's certificate list as used in the first/original session.</p> <h2>RETURNS</h2>
<p>a pointer to a <b>gnutls_datum_t</b> containing the peer's certificates, or <b>NULL</b> in case of an error or if no certificate was used.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
