---

title: "gnutls_subject_alt_names_get(3)"
name: "gnutls_subject_alt_names_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_subject_alt_names_get/"
description: "gnutls_subject_alt_names_get – API function"
---

<p>gnutls_subject_alt_names_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_subject_alt_names_get(gnutls_subject_alt_names_t sans, unsigned int seq, unsigned int * san_type, gnutls_datum_t * san, gnutls_datum_t * othername_oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_subject_alt_names_t sans</dt> 
<dd>The alternative names</dd> 
<dt>unsigned int seq</dt> 
<dd>The index of the name to get</dd> 
<dt>unsigned int * san_type</dt> 
<dd>Will hold the type of the name (of <b>gnutls_subject_alt_names_t</b>)</dd> 
<dt>gnutls_datum_t * san</dt> 
<dd>The alternative name data (should be treated as constant)</dd> 
<dt>gnutls_datum_t * othername_oid</dt> 
<dd>The object identifier if <i>san_type</i> is <b>GNUTLS_SAN_OTHERNAME</b> (should be treated as constant)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a specific alternative name as stored in the <i>sans</i> type. The returned values should be treated as constant and valid for the lifetime of <i>sans</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the index is out of bounds, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
