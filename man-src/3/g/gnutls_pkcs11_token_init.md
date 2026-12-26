---

title: "gnutls_pkcs11_token_init(3)"
name: "gnutls_pkcs11_token_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_init/"
description: "gnutls_pkcs11_token_init – API function"
---

<p>gnutls_pkcs11_token_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_token_init(const char * token_url, const char * so_pin, const char * label);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * token_url</dt> 
<dd>A PKCS <b>11</b> URL specifying a token</dd> 
<dt>const char * so_pin</dt> 
<dd>Security Officer's PIN</dd> 
<dt>const char * label</dt> 
<dd>A name to be used for the token, at most 32 characters</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize (format) a token. If the token is at a factory defaults state the security officer's PIN given will be set to be the default. Otherwise it should match the officer's PIN.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
