---

title: "gnutls_session_set_data(3)"
name: "gnutls_session_set_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_set_data/"
description: "gnutls_session_set_data – API function"
---

<p>gnutls_session_set_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_set_data(gnutls_session_t session, const void * session_data, size_t session_data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const void * session_data</dt> 
<dd>is a pointer to space to hold the session.</dd> 
<dt>size_t session_data_size</dt> 
<dd>is the session's size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets all session parameters, in order to resume a previously established session. The session data given must be the one returned by <b>gnutls_session_get_data()</b>. This function should be called before <b>gnutls_handshake()</b>.</p>
<p>Keep in mind that session resuming is advisory. The server may choose not to resume the session, thus a full handshake will be performed.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
