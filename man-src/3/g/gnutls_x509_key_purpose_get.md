---

title: "gnutls_x509_key_purpose_get(3)"
name: "gnutls_x509_key_purpose_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_key_purpose_get/"
description: "gnutls_x509_key_purpose_get – API function"
---

<p>gnutls_x509_key_purpose_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_key_purpose_get(gnutls_x509_key_purposes_t p, unsigned idx, gnutls_datum_t * oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_key_purposes_t p</dt> 
<dd>The key purposes</dd> 
<dt>unsigned idx</dt> 
<dd>The index of the key purpose to retrieve</dd> 
<dt>gnutls_datum_t * oid</dt> 
<dd>Will hold the object identifier of the key purpose (to be treated as constant)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will retrieve the specified by the index key purpose in the purposes type. The object identifier will be a null terminated string.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the index is out of bounds, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
