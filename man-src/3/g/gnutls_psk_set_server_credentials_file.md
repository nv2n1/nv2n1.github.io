---

title: "gnutls_psk_set_server_credentials_file(3)"
name: "gnutls_psk_set_server_credentials_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_set_server_credentials_file/"
description: "gnutls_psk_set_server_credentials_file – API function"
---

<p>gnutls_psk_set_server_credentials_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_set_server_credentials_file(gnutls_psk_server_credentials_t res, const char * password_file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_psk_server_credentials_t res</dt> 
<dd>is a <b>gnutls_psk_server_credentials_t</b> type.</dd> 
<dt>const char * password_file</dt> 
<dd>is the PSK password file (passwd.psk)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the password file, in a <b>gnutls_psk_server_credentials_t</b> type. This password file holds usernames and keys and will be used for PSK authentication.</p>
<p>Each entry in the file consists of a username, followed by a colon (':') and a hex-encoded key. If the username contains a colon or any other special character, it can be hex-encoded preceded by a</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
