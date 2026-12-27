---
title: "gnutls_fips140_get_operation_state(3)"
name: "gnutls_fips140_get_operation_state"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_fips140_get_operation_state/"
description: "gnutls_fips140_get_operation_state – API function"
---

<p>gnutls_fips140_get_operation_state – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_fips140_operation_state_t gnutls_fips140_get_operation_state(gnutls_fips140_context_t context);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_fips140_context_t context</dt> 
<dd>a <b>gnutls_fips140_context_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the previous operation state of <i>context</i> in terms of FIPS.</p> <h2>RETURNS</h2>
<p>a <b>gnutls_fips140_operation_state_t</b></p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
