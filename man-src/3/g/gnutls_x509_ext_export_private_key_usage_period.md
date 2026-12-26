---

title: "gnutls_x509_ext_export_private_key_usage_period(3)"
name: "gnutls_x509_ext_export_private_key_usage_period"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_export_private_key_usage_period/"
description: "gnutls_x509_ext_export_private_key_usage_period – API function"
---

<p>gnutls_x509_ext_export_private_key_usage_period – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_export_private_key_usage_period(time_t activation, time_t expiration, gnutls_datum_t * ext);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>time_t activation</dt> 
<dd>The activation time</dd> 
<dt>time_t expiration</dt> 
<dd>The expiration time</dd> 
<dt>gnutls_datum_t * ext</dt> 
<dd>The DER-encoded extension data; must be freed using <b>gnutls_free()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the periods provided to a private key usage DER encoded extension (2.5.29.16). The <i>ext</i> data will be allocated using <b>gnutls_malloc()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
