---

title: "gnutls_ocsp_resp_import(3)"
name: "gnutls_ocsp_resp_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_import/"
description: "gnutls_ocsp_resp_import – API function"
---

<p>gnutls_ocsp_resp_import – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_import(gnutls_ocsp_resp_t resp, const gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_t resp</dt> 
<dd>The data to store the parsed response.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>DER encoded OCSP response.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given DER encoded OCSP response to the native <b>gnutls_ocsp_resp_t</b> format. It also decodes the Basic OCSP Response part, if any. The output will be stored in <i>resp</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
