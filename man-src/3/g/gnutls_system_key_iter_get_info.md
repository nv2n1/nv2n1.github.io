---
title: "gnutls_system_key_iter_get_info(3)"
name: "gnutls_system_key_iter_get_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_system_key_iter_get_info/"
description: "gnutls_system_key_iter_get_info – API function"
---

<p>gnutls_system_key_iter_get_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/system-keys.h&gt;
int gnutls_system_key_iter_get_info(gnutls_system_key_iter_t * iter, unsigned cert_type, char ** cert_url, char ** key_url, char ** label, gnutls_datum_t * der, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_system_key_iter_t * iter</dt> 
<dd>an iterator of the system keys (must be set to <b>NULL</b> initially)</dd> 
<dt>unsigned cert_type</dt> 
<dd>A value of gnutls_certificate_type_t which indicates the type of certificate to look for</dd> 
<dt>char ** cert_url</dt> 
<dd>The certificate URL of the pair (may be <b>NULL</b>)</dd> 
<dt>char ** key_url</dt> 
<dd>The key URL of the pair (may be <b>NULL</b>)</dd> 
<dt>char ** label</dt> 
<dd>The friendly name (if any) of the pair (may be <b>NULL</b>)</dd> 
<dt>gnutls_datum_t * der</dt> 
<dd>if non-NULL the DER data of the certificate</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return on each call a certificate and key pair URLs, as well as a label associated with them, and the DER-encoded certificate. When the iteration is complete it will return <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b>.</p>
<p>Typically <i>cert_type</i> should be <b>GNUTLS_CRT_X509</b>.</p>
<p>All values set are allocated and must be cleared using <b>gnutls_free()</b>,</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
