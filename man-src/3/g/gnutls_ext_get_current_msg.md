---
title: "gnutls_ext_get_current_msg(3)"
name: "gnutls_ext_get_current_msg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ext_get_current_msg/"
description: "gnutls_ext_get_current_msg – API function"
---

<p>gnutls_ext_get_current_msg – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_ext_get_current_msg(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>a <b>gnutls_session_t</b> opaque pointer</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function allows an extension handler to obtain the message this extension is being called from. The returned value is a single entry of the <b>gnutls_ext_flags_t</b> enumeration. That is, if an extension was registered with the <b>GNUTLS_EXT_FLAG_HRR</b> and <b>GNUTLS_EXT_FLAG_EE</b> flags, the value when called during parsing of the encrypted extensions message will be <b>GNUTLS_EXT_FLAG_EE</b>.</p>
<p>If not called under an extension handler, its value is undefined.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
