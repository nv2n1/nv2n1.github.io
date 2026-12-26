---

title: "gnutls_transport_set_errno(3)"
name: "gnutls_transport_set_errno"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_errno/"
description: "gnutls_transport_set_errno – API function"
---

<p>gnutls_transport_set_errno – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_errno(gnutls_session_t session, int err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int err</dt> 
<dd>error value to store in session-specific errno variable.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store <i>err</i> in the session-specific errno variable. Useful values for <i>err</i> are EINTR, EAGAIN and EMSGSIZE, other values are treated will be treated as real errors in the push/pull function.</p>
<p>This function is useful in replacement push and pull functions set by <b>gnutls_transport_set_push_function()</b> and <b>gnutls_transport_set_pull_function()</b> under Windows, where the replacements may not have access to the same <i>errno</i> variable that is used by GnuTLS (e.g., the application is linked to msvcr71.dll and gnutls is linked to msvcrt.dll).</p>
<p>This function is unreliable if you are using the same <br/> <i>session</i> in different threads for sending and receiving.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
