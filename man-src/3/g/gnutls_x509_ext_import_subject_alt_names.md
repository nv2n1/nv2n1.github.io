---

title: "gnutls_x509_ext_import_subject_alt_names(3)"
name: "gnutls_x509_ext_import_subject_alt_names"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_import_subject_alt_names/"
description: "gnutls_x509_ext_import_subject_alt_names – API function"
---

<p>gnutls_x509_ext_import_subject_alt_names – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_import_subject_alt_names(const gnutls_datum_t * ext, gnutls_subject_alt_names_t sans, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>The DER-encoded extension data</dd> 
<dt>gnutls_subject_alt_names_t sans</dt> 
<dd>The alternative names</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the alternative names in the provided DER-encoded SubjectAltName PKIX extension, to a <b>gnutls_subject_alt_names_t</b> type. <i>sans</i> must be initialized.</p>
<p>This function will succeed even if there no subject alternative names in the structure.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
