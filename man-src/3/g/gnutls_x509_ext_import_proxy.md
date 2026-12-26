---

title: "gnutls_x509_ext_import_proxy(3)"
name: "gnutls_x509_ext_import_proxy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_import_proxy/"
description: "gnutls_x509_ext_import_proxy – API function"
---

<p>gnutls_x509_ext_import_proxy – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_import_proxy(const gnutls_datum_t * ext, int * pathlen, char ** policyLanguage, char ** policy, size_t * sizeof_policy);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>the DER encoded extension data</dd> 
<dt>int * pathlen</dt> 
<dd>pointer to output integer indicating path length (may be NULL), non-negative error codes indicate a present pCPathLenConstraint field and the actual value, -1 indicate that the field is absent.</dd> 
<dt>char ** policyLanguage</dt> 
<dd>output variable with OID of policy language</dd> 
<dt>char ** policy</dt> 
<dd>output variable with policy data</dd> 
<dt>size_t * sizeof_policy</dt> 
<dd>output variable with size of policy data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the information from a proxy certificate extension. It reads the ProxyCertInfo X.509 extension (1.3.6.1.5.5.7.1.14). The <i>policyLanguage</i> and <i>policy</i> values must be deinitialized using <b>gnutls_free()</b> after use.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
