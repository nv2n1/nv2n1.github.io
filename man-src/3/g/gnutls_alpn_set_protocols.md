---

title: "gnutls_alpn_set_protocols(3)"
name: "gnutls_alpn_set_protocols"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_alpn_set_protocols/"
description: "gnutls_alpn_set_protocols – API function"
---

<p>gnutls_alpn_set_protocols – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_alpn_set_protocols(gnutls_session_t session, const gnutls_datum_t * protocols, unsigned protocols_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const gnutls_datum_t * protocols</dt> 
<dd>is the protocol names to add.</dd> 
<dt>unsigned protocols_size</dt> 
<dd>the number of protocols to add.</dd> 
<dt>unsigned int flags</dt> 
<dd>zero or a sequence of <b>gnutls_alpn_flags_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be used by both clients and servers, to declare the supported ALPN protocols, which are used during negotiation with peer.</p>
<p>See <b>gnutls_alpn_flags_t</b> description for the documentation of available flags.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p>
<p>Since 3.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
