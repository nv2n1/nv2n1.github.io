---

title: "gnutls_x509_ext_import_authority_key_id(3)"
name: "gnutls_x509_ext_import_authority_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_import_authority_key_id/"
description: "gnutls_x509_ext_import_authority_key_id – API function"
---

<p>gnutls_x509_ext_import_authority_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_import_authority_key_id(const gnutls_datum_t * ext, gnutls_x509_aki_t aki, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>a DER encoded extension</dd> 
<dt>gnutls_x509_aki_t aki</dt> 
<dd>An initialized authority key identifier type</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the subject key ID stored in the provided AuthorityKeyIdentifier extension.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the extension is not present, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
