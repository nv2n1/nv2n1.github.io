---
title: "gnutls_x509_trust_list_set_ptr(3)"
name: "gnutls_x509_trust_list_set_ptr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_set_ptr/"
description: "gnutls_x509_trust_list_set_ptr – API function"
---

<p>gnutls_x509_trust_list_set_ptr – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_x509_trust_list_set_ptr(gnutls_x509_trust_list_t tlist, void * ptr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t tlist</dt> 
<dd>is a <b>gnutls_x509_trust_list_t</b> type.</dd> 
<dt>void * ptr</dt> 
<dd>is the user pointer</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set (associate) the user given pointer <i>ptr</i> to the tlist structure. This pointer can be accessed with <b>gnutls_x509_trust_list_get_ptr()</b>. Useful in the callback function gnutls_x509_trust_list_set_getissuer_function.</p> <h2>SINCE</h2>
<p>3.7.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
