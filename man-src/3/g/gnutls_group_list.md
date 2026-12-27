---
title: "gnutls_group_list(3)"
name: "gnutls_group_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_group_list/"
description: "gnutls_group_list – API function"
---

<p>gnutls_group_list – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const gnutls_group_t * gnutls_group_list( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Get the list of supported elliptic curves.</p>
<p>This function is not thread safe.</p> <h2>RETURNS</h2>
<p>Return a (0)-terminated list of <b>gnutls_group_t</b> integers indicating the available groups.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
