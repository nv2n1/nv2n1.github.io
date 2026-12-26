---

title: "gnutls_pkcs11_add_provider(3)"
name: "gnutls_pkcs11_add_provider"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_add_provider/"
description: "gnutls_pkcs11_add_provider – API function"
---

<p>gnutls_pkcs11_add_provider – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_add_provider(const char * name, const char * params);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * name</dt> 
<dd>The filename of the module</dd> 
<dt>const char * params</dt> 
<dd>should be NULL or a known string (see description)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will load and add a PKCS 11 module to the module list used in gnutls. After this function is called the module will be used for PKCS 11 operations.</p>
<p>When loading a module to be used for certificate verification, use the string 'trusted' as <i>params</i> .</p>
<p>Note that this function is not thread safe.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
