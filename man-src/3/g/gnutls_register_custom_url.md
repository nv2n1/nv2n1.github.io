---
title: "gnutls_register_custom_url(3)"
name: "gnutls_register_custom_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_register_custom_url/"
description: "gnutls_register_custom_url – API function"
---

<p>gnutls_register_custom_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/urls.h&gt;
int gnutls_register_custom_url(const gnutls_custom_url_st * st);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_custom_url_st * st</dt> 
<dd>A <b>gnutls_custom_url_st</b> structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Register a custom URL. This will affect the following functions: <b>gnutls_url_is_supported()</b>, <b>gnutls_privkey_import_url()</b>, gnutls_pubkey_import_url, <b>gnutls_x509_crt_import_url()</b> and all functions that depend on them, e.g., <b>gnutls_certificate_set_x509_key_file2()</b>.</p>
<p>The provided structure and callback functions must be valid throughout the lifetime of the process. The registration of an existing URL type will fail with <b>GNUTLS_E_INVALID_REQUEST</b>. Since GnuTLS 3.5.0 this function can be used to override the builtin URLs.</p>
<p>This function is not thread safe.</p> <h2>RETURNS</h2>
<p>returns zero if the given structure was imported or a negative value otherwise.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
