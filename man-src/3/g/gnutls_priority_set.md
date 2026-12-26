---

title: "gnutls_priority_set(3)"
name: "gnutls_priority_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_set/"
description: "gnutls_priority_set – API function"
---

<p>gnutls_priority_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_priority_set(gnutls_session_t session, gnutls_priority_t priority);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_priority_t priority</dt> 
<dd>is a <b>gnutls_priority_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the priorities to use on the ciphers, key exchange methods, and macs. Note that this function is expected to be called once per session; when called multiple times (e.g., before a re-handshake, the caller should make sure that any new settings are not incompatible with the original session).</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
