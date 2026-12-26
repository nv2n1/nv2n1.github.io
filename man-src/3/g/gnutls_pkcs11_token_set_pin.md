---

title: "gnutls_pkcs11_token_set_pin(3)"
name: "gnutls_pkcs11_token_set_pin"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_set_pin/"
description: "gnutls_pkcs11_token_set_pin – API function"
---

<p>gnutls_pkcs11_token_set_pin – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_token_set_pin(const char * token_url, const char * oldpin, const char * newpin, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * token_url</dt> 
<dd>A PKCS <b>11</b> URL specifying a token</dd> 
<dt>const char * oldpin</dt> 
<dd>old user's PIN</dd> 
<dt>const char * newpin</dt> 
<dd>new user's PIN</dd> 
<dt>unsigned int flags</dt> 
<dd>one of <b>gnutls_pin_flag_t</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will modify or set a user or administrator's PIN for the given token. If it is called to set a PIN for first time the oldpin must be <b>NULL</b>. When setting the admin's PIN with the <b>GNUTLS_PIN_SO</b> flag, the <i>oldpin</i> value must be provided (this requirement is relaxed after GnuTLS 3.6.5 since which the PIN will be requested if missing).</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
