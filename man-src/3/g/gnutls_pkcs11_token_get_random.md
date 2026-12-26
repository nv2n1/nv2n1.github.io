---

title: "gnutls_pkcs11_token_get_random(3)"
name: "gnutls_pkcs11_token_get_random"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_get_random/"
description: "gnutls_pkcs11_token_get_random – API function"
---

<p>gnutls_pkcs11_token_get_random – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_token_get_random(const char * token_url, void * rnddata, size_t len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * token_url</dt> 
<dd>A PKCS <b>11</b> URL specifying a token</dd> 
<dt>void * rnddata</dt> 
<dd>A pointer to the memory area to be filled with random data</dd> 
<dt>size_t len</dt> 
<dd>The number of bytes of randomness to request</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will get random data from the given token. It will store rnddata and fill the memory pointed to by rnddata with len random bytes from the token.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
