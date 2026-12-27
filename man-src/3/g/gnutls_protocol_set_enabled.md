---
title: "gnutls_protocol_set_enabled(3)"
name: "gnutls_protocol_set_enabled"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_protocol_set_enabled/"
description: "gnutls_protocol_set_enabled – API function"
---

<p>gnutls_protocol_set_enabled – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_protocol_set_enabled(gnutls_protocol_t version, unsigned int enabled);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_protocol_t version</dt> 
<dd>is a (gnutls) version number</dd> 
<dt>unsigned int enabled</dt> 
<dd>whether to enable the protocol</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Control the previous system-wide setting that marked <i>version</i> as enabled or disabled. Calling this function is allowed only if allowlisting mode is set in the configuration file, and only if the system-wide TLS priority string has not been initialized yet. The intended usage is to provide applications with a way to expressly deviate from the distribution or site defaults inherited from the configuration file. The modification is composable with further modifications performed through the priority string mechanism.</p>
<p>This function is not thread-safe and is intended to be called in the main thread at the beginning of the process execution.</p> <h2>RETURNS</h2>
<p>0 on success or negative error code otherwise.</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
