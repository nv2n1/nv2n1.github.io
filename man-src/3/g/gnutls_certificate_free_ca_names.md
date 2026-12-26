---

title: "gnutls_certificate_free_ca_names(3)"
name: "gnutls_certificate_free_ca_names"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_free_ca_names/"
description: "gnutls_certificate_free_ca_names – API function"
---

<p>gnutls_certificate_free_ca_names – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_free_ca_names(gnutls_certificate_credentials_t sc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will delete all the CA name in the given credentials. Clients may call this to save some memory since in client side the CA names are not used. Servers might want to use this function if a large list of trusted CAs is present and sending the names of it would just consume bandwidth without providing information to client.</p>
<p>CA names are used by servers to advertise the CAs they support to clients.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
