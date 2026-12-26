---

title: "gnutls_x509_trust_list_add_cas(3)"
name: "gnutls_x509_trust_list_add_cas"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_add_cas/"
description: "gnutls_x509_trust_list_add_cas – API function"
---

<p>gnutls_x509_trust_list_add_cas – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_add_cas(gnutls_x509_trust_list_t list, const gnutls_x509_crt_t * clist, unsigned clist_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>const gnutls_x509_crt_t * clist</dt> 
<dd>A list of CAs</dd> 
<dt>unsigned clist_size</dt> 
<dd>The length of the CA list</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from <b>gnutls_trust_list_flags_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add the given certificate authorities to the trusted list. The CAs in <i>clist</i> must not be deinitialized during the lifetime of <i>list</i> .</p>
<p>If the flag <b>GNUTLS_TL_NO_DUPLICATES</b> is specified, then this function will ensure that no duplicates will be present in the final trust list.</p>
<p>If the flag <b>GNUTLS_TL_NO_DUPLICATE_KEY</b> is specified, then this function will ensure that no certificates with the same key are present in the final trust list.</p>
<p>If either <b>GNUTLS_TL_NO_DUPLICATE_KEY</b> or <b>GNUTLS_TL_NO_DUPLICATES</b> are given, <b>gnutls_x509_trust_list_deinit()</b> must be called with parameter <br/> <i>all</i> being 1.</p> <h2>RETURNS</h2>
<p>The number of added elements is returned; that includes duplicate entries.</p> <h2>SINCE</h2>
<p>3.0.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
