---

title: "gnutls_psk_set_server_credentials_hint(3)"
name: "gnutls_psk_set_server_credentials_hint"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_set_server_credentials_hint/"
description: "gnutls_psk_set_server_credentials_hint – API function"
---

<p>gnutls_psk_set_server_credentials_hint – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_set_server_credentials_hint(gnutls_psk_server_credentials_t res, const char * hint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_psk_server_credentials_t res</dt> 
<dd>is a <b>gnutls_psk_server_credentials_t</b> type.</dd> 
<dt>const char * hint</dt> 
<dd>is the PSK identity hint string</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the identity hint, in a <b>gnutls_psk_server_credentials_t</b> type. This hint is sent to the client to help it chose a good PSK credential (i.e., username and password).</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
