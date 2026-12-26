---

title: "gnutls_pkcs11_get_pin_function(3)"
name: "gnutls_pkcs11_get_pin_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_get_pin_function/"
description: "gnutls_pkcs11_get_pin_function – API function"
---

<p>gnutls_pkcs11_get_pin_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
gnutls_pin_callback_t gnutls_pkcs11_get_pin_function(void ** userdata);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void ** userdata</dt> 
<dd>data to be supplied to callback</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the callback function set using <b>gnutls_pkcs11_set_pin_function()</b>.</p> <h2>RETURNS</h2>
<p>The function set or NULL otherwise.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
