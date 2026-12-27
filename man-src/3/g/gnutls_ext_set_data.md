---
title: "gnutls_ext_set_data(3)"
name: "gnutls_ext_set_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ext_set_data/"
description: "gnutls_ext_set_data – API function"
---

<p>gnutls_ext_set_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_ext_set_data(gnutls_session_t session, unsigned tls_id, gnutls_ext_priv_data_t data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>a <b>gnutls_session_t</b> opaque pointer</dd> 
<dt>unsigned tls_id</dt> 
<dd>the numeric id of the extension</dd> 
<dt>gnutls_ext_priv_data_t data</dt> 
<dd>the private data to set</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function allows an extension handler to store data in the current session and retrieve them later on. The set data will be deallocated using the gnutls_ext_deinit_data_func.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
