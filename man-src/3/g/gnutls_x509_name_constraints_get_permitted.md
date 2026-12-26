---

title: "gnutls_x509_name_constraints_get_permitted(3)"
name: "gnutls_x509_name_constraints_get_permitted"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_name_constraints_get_permitted/"
description: "gnutls_x509_name_constraints_get_permitted – API function"
---

<p>gnutls_x509_name_constraints_get_permitted – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_name_constraints_get_permitted(gnutls_x509_name_constraints_t nc, unsigned idx, unsigned * type, gnutls_datum_t * name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_name_constraints_t nc</dt> 
<dd>the extracted name constraints</dd> 
<dt>unsigned idx</dt> 
<dd>the index of the constraint</dd> 
<dt>unsigned * type</dt> 
<dd>the type of the constraint (of type gnutls_x509_subject_alt_name_t)</dd> 
<dt>gnutls_datum_t * name</dt> 
<dd>the name in the constraint (of the specific type)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return an intermediate type containing the name constraints of the provided CA certificate. That structure can be used in combination with <b>gnutls_x509_name_constraints_check()</b> to verify whether a server's name is in accordance with the constraints.</p>
<p>The name should be treated as constant and valid for the lifetime of <i>nc</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the extension is not present, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
