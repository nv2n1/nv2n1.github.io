---

title: "gnutls_x509_trust_list_add_named_crt(3)"
name: "gnutls_x509_trust_list_add_named_crt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_add_named_crt/"
description: "gnutls_x509_trust_list_add_named_crt – API function"
---

<p>gnutls_x509_trust_list_add_named_crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_add_named_crt(gnutls_x509_trust_list_t list, gnutls_x509_crt_t cert, const void * name, size_t name_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>A certificate</dd> 
<dt>const void * name</dt> 
<dd>An identifier for the certificate</dd> 
<dt>size_t name_size</dt> 
<dd>The size of the identifier</dd> 
<dt>unsigned int flags</dt> 
<dd>should be 0.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add the given certificate to the trusted list and associate it with a name. The certificate will not be be used for verification with <b>gnutls_x509_trust_list_verify_crt()</b> but with <b>gnutls_x509_trust_list_verify_named_crt()</b> or <b>gnutls_x509_trust_list_verify_crt2()</b> - the latter only since GnuTLS 3.4.0 and if a hostname is provided.</p>
<p>In principle this function can be used to set individual &quot;server&quot; certificates that are trusted by the user for that specific server but for no other purposes.</p>
<p>The certificate <i>cert</i> must not be deinitialized during the lifetime of the <i>list</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
