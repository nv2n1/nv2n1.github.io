---

title: "gnutls_x509_trust_list_remove_cas(3)"
name: "gnutls_x509_trust_list_remove_cas"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_remove_cas/"
description: "gnutls_x509_trust_list_remove_cas – API function"
---

<p>gnutls_x509_trust_list_remove_cas – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_remove_cas(gnutls_x509_trust_list_t list, const gnutls_x509_crt_t * clist, unsigned clist_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>const gnutls_x509_crt_t * clist</dt> 
<dd>A list of CAs</dd> 
<dt>unsigned clist_size</dt> 
<dd>The length of the CA list</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will remove the given certificate authorities from the trusted list.</p>
<p>Note that this function can accept certificates and authorities not yet known. In that case they will be kept in a separate block list that will be used during certificate verification. Unlike <b>gnutls_x509_trust_list_add_cas()</b> there is no deinitialization restriction for certificate list provided in this function.</p> <h2>RETURNS</h2>
<p>The number of removed elements is returned.</p> <h2>SINCE</h2>
<p>3.1.10</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
