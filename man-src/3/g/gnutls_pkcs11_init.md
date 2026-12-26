---

title: "gnutls_pkcs11_init(3)"
name: "gnutls_pkcs11_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_init/"
description: "gnutls_pkcs11_init – API function"
---

<p>gnutls_pkcs11_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_init(unsigned int flags, const char * deprecated_config_file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int flags</dt> 
<dd>An ORed sequence of <b>GNUTLS_PKCS11_FLAG_</b>*</dd> 
<dt>const char * deprecated_config_file</dt> 
<dd>either NULL or the location of a deprecated configuration file</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize the PKCS 11 subsystem in gnutls. It will read configuration files if <b>GNUTLS_PKCS11_FLAG_AUTO</b> is used or allow you to independently load PKCS 11 modules using <b>gnutls_pkcs11_add_provider()</b> if <b>GNUTLS_PKCS11_FLAG_MANUAL</b> is specified.</p>
<p>You don't need to call this function since GnuTLS 3.3.0 because it is being called during the first request PKCS 11 operation. That call will assume the <b>GNUTLS_PKCS11_FLAG_AUTO</b> flag. If another flags are required then it must be called independently prior to any PKCS 11 operation.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
