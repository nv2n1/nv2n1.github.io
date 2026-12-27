---
title: "gnutls_system_key_add_x509(3)"
name: "gnutls_system_key_add_x509"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_system_key_add_x509/"
description: "gnutls_system_key_add_x509 – API function"
---

<p>gnutls_system_key_add_x509 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/system-keys.h&gt;
int gnutls_system_key_add_x509(gnutls_x509_crt_t crt, gnutls_x509_privkey_t privkey, const char * label, char ** cert_url, char ** key_url);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>the certificate to be added</dd> 
<dt>gnutls_x509_privkey_t privkey</dt> 
<dd>the key to be added</dd> 
<dt>const char * label</dt> 
<dd>the friendly name to describe the key</dd> 
<dt>char ** cert_url</dt> 
<dd>if non-NULL it will contain an allocated value with the certificate URL</dd> 
<dt>char ** key_url</dt> 
<dd>if non-NULL it will contain an allocated value with the key URL</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will added the given key and certificate pair, to the system list.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
