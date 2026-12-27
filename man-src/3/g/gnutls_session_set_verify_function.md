---
title: "gnutls_session_set_verify_function(3)"
name: "gnutls_session_set_verify_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_set_verify_function/"
description: "gnutls_session_set_verify_function – API function"
---

<p>gnutls_session_set_verify_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_session_set_verify_function(gnutls_session_t session, gnutls_certificate_verify_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_certificate_verify_function * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a callback to be called when peer's certificate has been received in order to verify it on receipt rather than doing after the handshake is completed. This overrides any callback set using <b>gnutls_certificate_set_verify_function()</b>.</p>
<p>The callback's function prototype is: int (*callback)(gnutls_session_t);</p>
<p>If the callback function is provided then gnutls will call it, in the handshake, just after the certificate message has been received. To verify or obtain the certificate the <b>gnutls_certificate_verify_peers2()</b>, <b>gnutls_certificate_type_get()</b>, <b>gnutls_certificate_get_peers()</b> functions can be used.</p>
<p>The callback function should return 0 for the handshake to continue or non-zero to terminate.</p> <h2>SINCE</h2>
<p>3.4.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
