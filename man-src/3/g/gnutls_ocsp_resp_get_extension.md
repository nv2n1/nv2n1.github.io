---

title: "gnutls_ocsp_resp_get_extension(3)"
name: "gnutls_ocsp_resp_get_extension"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_get_extension/"
description: "gnutls_ocsp_resp_get_extension – API function"
---

<p>gnutls_ocsp_resp_get_extension – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_get_extension(gnutls_ocsp_resp_const_t resp, unsigned indx, gnutls_datum_t * oid, unsigned int * critical, gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>Specifies which extension OID to get. Use (0) to get the first one.</dd> 
<dt>gnutls_datum_t * oid</dt> 
<dd>will hold newly allocated buffer with OID of extension, may be NULL</dd> 
<dt>unsigned int * critical</dt> 
<dd>output variable with critical flag, may be NULL.</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>will hold newly allocated buffer with extension data, may be NULL</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return all information about the requested extension in the OCSP response. The information returned is the OID, the critical flag, and the data itself. The extension OID will be stored as a string. Any of <i>oid</i> , <i>critical</i> , and <i>data</i> may be NULL which means that the caller is not interested in getting that information back.</p>
<p>The caller needs to deallocate memory by calling <b>gnutls_free()</b> on <br/> <i>oid</i> -&gt;data and <i>data</i> -&gt;data.</p>
<p>Since 3.7.0 <i>oid</i> -&gt;size does not account for the terminating null byte.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned. If you have reached the last extension available <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
