---
title: "gnutls_ocsp_resp_list_import2(3)"
name: "gnutls_ocsp_resp_list_import2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_list_import2/"
description: "gnutls_ocsp_resp_list_import2 – API function"
---

<p>gnutls_ocsp_resp_list_import2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_list_import2(gnutls_ocsp_resp_t ** ocsps, unsigned int * size, const gnutls_datum_t * resp_data, gnutls_x509_crt_fmt_t format, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_t ** ocsps</dt> 
<dd>Will hold the parsed OCSP response list.</dd> 
<dt>unsigned int * size</dt> 
<dd>It will contain the size of the list.</dd> 
<dt>const gnutls_datum_t * resp_data</dt> 
<dd>The PEM encoded OCSP list.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of <b>GNUTLS_X509_FMT_PEM</b> or <b>GNUTLS_X509_FMT_DER</b></dd> 
<dt>unsigned int flags</dt> 
<dd>must be (0) or an OR'd sequence of gnutls_certificate_import_flags.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given PEM encoded OCSP response list to the native gnutls_ocsp_resp_t format. The output will be stored in <i>ocsps</i> which will be allocated and initialized.</p>
<p>The OCSP responses should have a header of &quot;OCSP RESPONSE&quot;.</p>
<p>To deinitialize responses, you need to deinitialize each <b>gnutls_ocsp_resp_t</b> structure independently, and use <b>gnutls_free()</b> at <i>ocsps</i> .</p>
<p>In PEM files, when no OCSP responses are detected <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>RETURNS</h2>
<p>the number of responses read or a negative error value.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
