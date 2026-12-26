---

title: "gnutls_sign_algorithm_get_client(3)"
name: "gnutls_sign_algorithm_get_client"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_sign_algorithm_get_client/"
description: "gnutls_sign_algorithm_get_client – API function"
---

<p>gnutls_sign_algorithm_get_client – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_sign_algorithm_get_client(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the signature algorithm that is (or will be) used in this session by the client to sign data. This function should be used only with TLS 1.2 or later.</p> <h2>RETURNS</h2>
<p>The sign algorithm or <b>GNUTLS_SIGN_UNKNOWN</b>.</p> <h2>SINCE</h2>
<p>3.1.11</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
