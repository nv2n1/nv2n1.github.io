---

title: "gnutls_certificate_activation_time_peers(3)"
name: "gnutls_certificate_activation_time_peers"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_activation_time_peers/"
description: "gnutls_certificate_activation_time_peers – API function"
---

<p>gnutls_certificate_activation_time_peers – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
time_t gnutls_certificate_activation_time_peers(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the peer's certificate activation time.</p> <h2>RETURNS</h2>
<p>(time_t)-1 on error.</p> <h2>DEPRECATED</h2>
<p><b>gnutls_certificate_verify_peers2()</b> now verifies activation times.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
