---

title: "gnutls_alpn_get_selected_protocol(3)"
name: "gnutls_alpn_get_selected_protocol"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_alpn_get_selected_protocol/"
description: "gnutls_alpn_get_selected_protocol – API function"
---

<p>gnutls_alpn_get_selected_protocol – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_alpn_get_selected_protocol(gnutls_session_t session, gnutls_datum_t * protocol);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t * protocol</dt> 
<dd>will hold the protocol name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function allows you to get the negotiated protocol name. The returned protocol should be treated as opaque, constant value and only valid during the session life.</p>
<p>The selected protocol is the first supported by the list sent by the client.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p>
<p>Since 3.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
