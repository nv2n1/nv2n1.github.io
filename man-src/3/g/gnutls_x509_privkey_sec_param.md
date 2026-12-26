---

title: "gnutls_x509_privkey_sec_param(3)"
name: "gnutls_x509_privkey_sec_param"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_sec_param/"
description: "gnutls_x509_privkey_sec_param – API function"
---

<p>gnutls_x509_privkey_sec_param – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
gnutls_sec_param_t gnutls_x509_privkey_sec_param(gnutls_x509_privkey_t key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>a key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the security parameter appropriate with this private key.</p> <h2>RETURNS</h2>
<p>On success, a valid security parameter is returned otherwise <b>GNUTLS_SEC_PARAM_UNKNOWN</b> is returned.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
