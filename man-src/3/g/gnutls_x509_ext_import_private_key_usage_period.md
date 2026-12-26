---

title: "gnutls_x509_ext_import_private_key_usage_period(3)"
name: "gnutls_x509_ext_import_private_key_usage_period"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_import_private_key_usage_period/"
description: "gnutls_x509_ext_import_private_key_usage_period – API function"
---

<p>gnutls_x509_ext_import_private_key_usage_period – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_import_private_key_usage_period(const gnutls_datum_t * ext, time_t * activation, time_t * expiration);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>the DER encoded extension data</dd> 
<dt>time_t * activation</dt> 
<dd>Will hold the activation time</dd> 
<dt>time_t * expiration</dt> 
<dd>Will hold the expiration time</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the expiration and activation times of the private key as written in the PKIX extension 2.5.29.16.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
