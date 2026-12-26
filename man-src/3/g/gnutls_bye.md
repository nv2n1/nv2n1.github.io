---

title: "gnutls_bye(3)"
name: "gnutls_bye"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_bye/"
description: "gnutls_bye – API function"
---

<p>gnutls_bye – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_bye(gnutls_session_t session, gnutls_close_request_t how);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_close_request_t how</dt> 
<dd>is an integer</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Terminates the current TLS/SSL connection. The connection should have been initiated using <b>gnutls_handshake()</b>. <i>how</i> should be one of <b>GNUTLS_SHUT_RDWR</b>, <b>GNUTLS_SHUT_WR</b>.</p>
<p>In case of <b>GNUTLS_SHUT_RDWR</b> the TLS session gets terminated and further receives and sends will be disallowed. If the return value is zero you may continue using the underlying transport layer. <b>GNUTLS_SHUT_RDWR</b> sends an alert containing a close request and waits for the peer to reply with the same message.</p>
<p>In case of <b>GNUTLS_SHUT_WR</b> the TLS session gets terminated and further sends will be disallowed. In order to reuse the connection you should wait for an EOF from the peer. <b>GNUTLS_SHUT_WR</b> sends an alert containing a close request.</p>
<p>Note that not all implementations will properly terminate a TLS connection. Some of them, usually for performance reasons, will terminate only the underlying transport layer, and thus not distinguishing between a malicious party prematurely terminating the connection and normal termination.</p>
<p>This function may also return <b>GNUTLS_E_AGAIN</b> or <b>GNUTLS_E_INTERRUPTED</b>; cf. <b>gnutls_record_get_direction()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code, see function documentation for entire semantics.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
