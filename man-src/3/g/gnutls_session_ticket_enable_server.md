---

title: "gnutls_session_ticket_enable_server(3)"
name: "gnutls_session_ticket_enable_server"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_ticket_enable_server/"
description: "gnutls_session_ticket_enable_server – API function"
---

<p>gnutls_session_ticket_enable_server – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_ticket_enable_server(gnutls_session_t session, const gnutls_datum_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const gnutls_datum_t * key</dt> 
<dd>key to encrypt session parameters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Request that the server should attempt session resumption using session tickets, i.e., by delegating storage to the client. <br/> <i>key</i> must be initialized using <b>gnutls_session_ticket_key_generate()</b>. To avoid leaking that key, use <b>gnutls_memset()</b> prior to releasing it.</p>
<p>The default ticket expiration time can be overridden using <b>gnutls_db_set_cache_expiration()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or an error code.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
