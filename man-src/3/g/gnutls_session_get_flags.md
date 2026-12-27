---
title: "gnutls_session_get_flags(3)"
name: "gnutls_session_get_flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_get_flags/"
description: "gnutls_session_get_flags – API function"
---

<p>gnutls_session_get_flags – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_session_get_flags(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a series (ORed) of flags, applicable for the current session.</p>
<p>This replaces individual informational functions such as <b>gnutls_safe_renegotiation_status()</b>, <b>gnutls_session_ext_master_secret_status()</b>, etc.</p> <h2>RETURNS</h2>
<p>An ORed sequence of flags (see <b>gnutls_session_flags_t</b>)</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
