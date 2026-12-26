---

title: "gnutls_psk_allocate_server_credentials(3)"
name: "gnutls_psk_allocate_server_credentials"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_allocate_server_credentials/"
description: "gnutls_psk_allocate_server_credentials – API function"
---

<p>gnutls_psk_allocate_server_credentials – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_allocate_server_credentials(gnutls_psk_server_credentials_t * sc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_psk_server_credentials_t * sc</dt> 
<dd>is a pointer to a <b>gnutls_psk_server_credentials_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allocate a gnutls_psk_server_credentials_t structure.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
