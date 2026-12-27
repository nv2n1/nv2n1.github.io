---
title: "gnutls_fips140_pop_context(3)"
name: "gnutls_fips140_pop_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_fips140_pop_context/"
description: "gnutls_fips140_pop_context – API function"
---

<p>gnutls_fips140_pop_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_fips140_pop_context( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Dissociate the FIPS context currently active on the current thread, reverting to the previously active context. If a cryptographic operation is ongoing in the current thread, e.g., <b>gnutls_aead_cipher_init()</b> is called but <b>gnutls_aead_cipher_deinit()</b> is not yet called, it returns an error <b>GNUTLS_E_INVALID_REQUEST</b>.</p>
<p>This function is no-op if FIPS140 is not compiled in nor enabled at run-time.</p> <h2>RETURNS</h2>
<p>0 upon success, a negative error code otherwise</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
