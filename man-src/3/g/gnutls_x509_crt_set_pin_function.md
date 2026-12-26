---

title: "gnutls_x509_crt_set_pin_function(3)"
name: "gnutls_x509_crt_set_pin_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_pin_function/"
description: "gnutls_x509_crt_set_pin_function – API function"
---

<p>gnutls_x509_crt_set_pin_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_x509_crt_set_pin_function(gnutls_x509_crt_t crt, gnutls_pin_callback_t fn, void * userdata);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>The certificate structure</dd> 
<dt>gnutls_pin_callback_t fn</dt> 
<dd>the callback</dd> 
<dt>void * userdata</dt> 
<dd>data associated with the callback</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a callback function to be used when it is required to access a protected object. This function overrides the global function set using <b>gnutls_pkcs11_set_pin_function()</b>.</p>
<p>Note that this callback is currently used only during the import of a PKCS <b>11</b> certificate with <b>gnutls_x509_crt_import_url()</b>.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
