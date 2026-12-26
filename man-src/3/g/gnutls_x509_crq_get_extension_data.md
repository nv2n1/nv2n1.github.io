---

title: "gnutls_x509_crq_get_extension_data(3)"
name: "gnutls_x509_crq_get_extension_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_extension_data/"
description: "gnutls_x509_crq_get_extension_data – API function"
---

<p>gnutls_x509_crq_get_extension_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_extension_data(gnutls_x509_crq_t crq, unsigned indx, void * data, size_t * sizeof_data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>Specifies which extension number to get. Use (0) to get the first one.</dd> 
<dt>void * data</dt> 
<dd>a pointer to a structure to hold the data (may be null)</dd> 
<dt>size_t * sizeof_data</dt> 
<dd>initially holds the size of <i>oid</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the requested extension data in the certificate. The extension data will be stored as a string in the provided buffer.</p>
<p>Use <b>gnutls_x509_crq_get_extension_info()</b> to extract the OID and critical flag. Use <b>gnutls_x509_crq_get_extension_by_oid()</b> instead, if you want to get data indexed by the extension OID rather than sequence.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code in case of an error. If your have reached the last extension available <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>SINCE</h2>
<p>2.8.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
