---

title: "gnutls_x509_trust_list_deinit(3)"
name: "gnutls_x509_trust_list_deinit"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_deinit/"
description: "gnutls_x509_trust_list_deinit – API function"
---

<p>gnutls_x509_trust_list_deinit – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_x509_trust_list_deinit(gnutls_x509_trust_list_t list, unsigned int all);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list to be deinitialized</dd> 
<dt>unsigned int all</dt> 
<dd>if non-zero it will deinitialize all the certificates and CRLs contained in the structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will deinitialize a trust list. Note that the <br/> <i>all</i> flag should be typically non-zero unless you have specified your certificates using <b>gnutls_x509_trust_list_add_cas()</b> and you want to prevent them from being deinitialized by this function.</p> <h2>SINCE</h2>
<p>3.0.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
