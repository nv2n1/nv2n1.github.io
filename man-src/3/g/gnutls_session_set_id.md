---

title: "gnutls_session_set_id(3)"
name: "gnutls_session_set_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_set_id/"
description: "gnutls_session_set_id – API function"
---

<p>gnutls_session_set_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_set_id(gnutls_session_t session, const gnutls_datum_t * sid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const gnutls_datum_t * sid</dt> 
<dd>the session identifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the session ID to be used in a client hello. This is a function intended for exceptional uses. Do not use this function unless you are implementing a custom protocol.</p>
<p>To set session resumption parameters use <b>gnutls_session_set_data()</b> instead.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>3.2.1</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
