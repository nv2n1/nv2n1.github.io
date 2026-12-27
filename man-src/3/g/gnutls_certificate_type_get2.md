---
title: "gnutls_certificate_type_get2(3)"
name: "gnutls_certificate_type_get2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_type_get2/"
description: "gnutls_certificate_type_get2 – API function"
---

<p>gnutls_certificate_type_get2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_certificate_type_t gnutls_certificate_type_get2(gnutls_session_t session, gnutls_ctype_target_t target);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_ctype_target_t target</dt> 
<dd>is a <b>gnutls_ctype_target_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the type of the certificate that a side is negotiated to use. The certificate type is by default X.509, unless an alternative certificate type is enabled by <b>gnutls_init()</b> and negotiated during the session.</p>
<p>The <i>target</i> parameter specifies whether to request the negotiated certificate type for the client (<b>GNUTLS_CTYPE_CLIENT</b>), or for the server (<b>GNUTLS_CTYPE_SERVER</b>). Additionally, in P2P mode connection set up where you don't know in advance who will be client and who will be server you can use the flag (<b>GNUTLS_CTYPE_OURS</b>) and (<b>GNUTLS_CTYPE_PEERS</b>) to retrieve the corresponding certificate types.</p>
<p>Resumed sessions will return the certificate type that was negotiated and used in the original session. That is, this function can be used to reliably determine the type of the certificate returned by <b>gnutls_certificate_get_peers()</b>.</p> <h2>RETURNS</h2>
<p>the currently used <b>gnutls_certificate_type_t</b> certificate type for the client or the server.</p> <h2>SINCE</h2>
<p>3.6.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
