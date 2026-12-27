---
title: "gnutls_ciphersuite_get(3)"
name: "gnutls_ciphersuite_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ciphersuite_get/"
description: "gnutls_ciphersuite_get – API function"
---

<p>gnutls_ciphersuite_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_ciphersuite_get(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the canonical name of negotiated TLS ciphersuite. The names returned by this function match the IANA registry, with one exception:</p>
<p>TLS_DHE_DSS_RC4_128_SHA { 0x00, 0x66 }</p>
<p>which is reserved for compatibility.</p>
<p>To get a detailed description of the current ciphersuite, it is recommended to use <b>gnutls_session_get_desc()</b>.</p> <h2>RETURNS</h2>
<p>a string that contains the canonical name of a TLS ciphersuite, or <b>NULL</b> if the handshake is not completed.</p> <h2>SINCE</h2>
<p>3.7.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
