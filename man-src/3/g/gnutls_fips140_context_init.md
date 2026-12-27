---
title: "gnutls_fips140_context_init(3)"
name: "gnutls_fips140_context_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_fips140_context_init/"
description: "gnutls_fips140_context_init – API function"
---

<p>gnutls_fips140_context_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_fips140_context_init(gnutls_fips140_context_t * context);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_fips140_context_t * context</dt> 
<dd>location to store <i>gnutls_fips140_context_t</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create and initialize the FIPS context object.</p> <h2>RETURNS</h2>
<p>0 upon success, a negative error code otherwise</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
