---
title: "gnutls_sign_set_secure_for_certs(3)"
name: "gnutls_sign_set_secure_for_certs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_sign_set_secure_for_certs/"
description: "gnutls_sign_set_secure_for_certs – API function"
---

<p>gnutls_sign_set_secure_for_certs – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_sign_set_secure_for_certs(gnutls_sign_algorithm_t sign, unsigned int secure);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_sign_algorithm_t sign</dt> 
<dd>the sign algorithm</dd> 
<dt>unsigned int secure</dt> 
<dd>whether to mark the sign algorithm secure for certificates</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Modify the previous system wide setting that marked <i>sign</i> as secure or insecure for the use in certificates. Calling this function is allowed only if allowlisting mode is set in the configuration file, and only if the system-wide TLS priority string has not been initialized yet. The intended usage is to provide applications with a way to expressly deviate from the distribution or site defaults inherited from the configuration file. The modification is composable with further modifications performed through the priority string mechanism.</p>
<p>This function is not thread-safe and is intended to be called in the main thread at the beginning of the process execution. When <i>secure</i> is true, <i>sign</i> is marked as secure for any use unlike <b>gnutls_sign_set_secure()</b>. Otherwise, it is marked as insecure only for the use in certificates. Use <b>gnutls_sign_set_secure()</b> to mark it insecure for any uses.</p> <h2>RETURNS</h2>
<p>0 on success or negative error code otherwise.</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
