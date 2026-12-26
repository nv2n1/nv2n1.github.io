---

title: "gnutls_certificate_set_params_function(3)"
name: "gnutls_certificate_set_params_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_params_function/"
description: "gnutls_certificate_set_params_function – API function"
---

<p>gnutls_certificate_set_params_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_params_function(gnutls_certificate_credentials_t res, gnutls_params_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a gnutls_certificate_credentials_t type</dd> 
<dt>gnutls_params_function * func</dt> 
<dd>is the function to be called</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a callback in order for the server to get the Diffie-Hellman or RSA parameters for certificate authentication. The callback should return <b>GNUTLS_E_SUCCESS</b> (0) on success.</p> <h2>DEPRECATED</h2>
<p>This function is unnecessary and discouraged on GnuTLS 3.6.0 or later. Since 3.6.0, DH parameters are negotiated following RFC7919.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
