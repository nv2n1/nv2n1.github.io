---

title: "gnutls_openpgp_send_cert(3)"
name: "gnutls_openpgp_send_cert"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_openpgp_send_cert/"
description: "gnutls_openpgp_send_cert – API function"
---

<p>gnutls_openpgp_send_cert – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_openpgp_send_cert(gnutls_session_t session, gnutls_openpgp_crt_status_t status);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>gnutls_openpgp_crt_status_t status</dt> 
<dd>is ignored</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is no-op.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_UNIMPLEMENTED_FEATURE</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
