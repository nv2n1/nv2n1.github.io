---

title: "gnutls_x509_crt_get_extension_info(3)"
name: "gnutls_x509_crt_get_extension_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_extension_info/"
description: "gnutls_x509_crt_get_extension_info – API function"
---

<p>gnutls_x509_crt_get_extension_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_extension_info(gnutls_x509_crt_t cert, unsigned indx, void * oid, size_t * oid_size, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>Specifies which extension OID to send. Use (0) to get the first one.</dd> 
<dt>void * oid</dt> 
<dd>a pointer to a structure to hold the OID</dd> 
<dt>size_t * oid_size</dt> 
<dd>initially holds the maximum size of <i>oid</i> , on return holds actual size of <i>oid</i> .</dd> 
<dt>unsigned int * critical</dt> 
<dd>output variable with critical flag, may be NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the requested extension OID in the certificate, and the critical flag for it. The extension OID will be stored as a string in the provided buffer. Use <b>gnutls_x509_crt_get_extension()</b> to extract the data.</p>
<p>If the buffer provided is not long enough to hold the output, then <br/> <i>oid_size</i> is updated and <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> will be returned. The <i>oid</i> returned will be null terminated, although <br/> <i>oid_size</i> will not account for the trailing null (the latter is not true for GnuTLS prior to 3.6.0).</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned. If you have reached the last extension available <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
