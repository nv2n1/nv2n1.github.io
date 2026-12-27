---
title: "gnutls_hpke_deinit(3)"
name: "gnutls_hpke_deinit"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hpke_deinit/"
description: "gnutls_hpke_deinit – API function"
---

<p>gnutls_hpke_deinit – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/hpke.h&gt;
int gnutls_hpke_deinit(gnutls_hpke_context_t ctx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hpke_context_t ctx</dt> 
<dd>The HPKE context to deinitialize.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function deinitializes the HPKE context and securely erases any sensitive information contained within it, such as keys and secrets. It is important to call this function when the HPKE context is no longer needed to prevent sensitive data from lingering in memory.</p> <h2>RETURNS</h2>
<p>0 on success, or a negative error code on failure.</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
