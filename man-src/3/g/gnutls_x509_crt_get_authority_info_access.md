---

title: "gnutls_x509_crt_get_authority_info_access(3)"
name: "gnutls_x509_crt_get_authority_info_access"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_authority_info_access/"
description: "gnutls_x509_crt_get_authority_info_access – API function"
---

<p>gnutls_x509_crt_get_authority_info_access – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_authority_info_access(gnutls_x509_crt_t crt, unsigned int seq, int what, gnutls_datum_t * data, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>Holds the certificate</dd> 
<dt>unsigned int seq</dt> 
<dd>specifies the sequence number of the access descriptor (0 for the first one, 1 for the second etc.)</dd> 
<dt>int what</dt> 
<dd>what data to get, a <b>gnutls_info_access_what_t</b> type.</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>output data to be freed with <b>gnutls_free()</b>.</dd> 
<dt>unsigned int * critical</dt> 
<dd>pointer to output integer that is set to non-zero if the extension is marked as critical (may be <b>NULL</b>)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Note that a simpler API to access the authority info data is provided by <b>gnutls_x509_aia_get()</b> and <b>gnutls_x509_ext_import_aia()</b>.</p>
<p>This function extracts the Authority Information Access (AIA) extension, see RFC 5280 section 4.2.2.1 for more information. The AIA extension holds a sequence of AccessDescription (AD) data.</p>
<p>The <i>seq</i> input parameter is used to indicate which member of the sequence the caller is interested in. The first member is 0, the second member 1 and so on. When the <i>seq</i> value is out of bounds, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p>
<p>The type of data returned in <i>data</i> is specified via <i>what</i> which should be <b>gnutls_info_access_what_t</b> values.</p>
<p>If <i>what</i> is <b>GNUTLS_IA_ACCESSMETHOD_OID</b> then <i>data</i> will hold the accessMethod OID (e.g., &quot;1.3.6.1.5.5.7.48.1&quot;).</p>
<p>If <i>what</i> is <b>GNUTLS_IA_ACCESSLOCATION_GENERALNAME_TYPE</b>, <i>data</i> will hold the accessLocation GeneralName type (e.g., &quot;uniformResourceIdentifier&quot;).</p>
<p>If <i>what</i> is <b>GNUTLS_IA_URI</b>, <i>data</i> will hold the accessLocation URI data. Requesting this <i>what</i> value leads to an error if the accessLocation is not of the &quot;uniformResourceIdentifier&quot; type.</p>
<p>If <i>what</i> is <b>GNUTLS_IA_OCSP_URI</b>, <i>data</i> will hold the OCSP URI. Requesting this <i>what</i> value leads to an error if the accessMethod is not 1.3.6.1.5.5.7.48.1 aka OCSP, or if accessLocation is not of the &quot;uniformResourceIdentifier&quot; type. In that case <b>GNUTLS_E_UNKNOWN_ALGORITHM</b> will be returned, and <i>seq</i> should be increased and this function called again.</p>
<p>If <i>what</i> is <b>GNUTLS_IA_CAISSUERS_URI</b>, <i>data</i> will hold the caIssuers URI. Requesting this <i>what</i> value leads to an error if the accessMethod is not 1.3.6.1.5.5.7.48.2 aka caIssuers, or if accessLocation is not of the &quot;uniformResourceIdentifier&quot; type. In that case handle as in <b>GNUTLS_IA_OCSP_URI</b>.</p>
<p>More <i>what</i> values may be allocated in the future as needed.</p>
<p>If <i>data</i> is NULL, the function does the same without storing the output data, that is, it will set <i>critical</i> and do error checking as usual.</p>
<p>The value of the critical flag is returned in * <i>critical</i> . Supply a NULL <i>critical</i> if you want the function to make sure the extension is non-critical, as required by RFC 5280.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, <b>GNUTLS_E_INVALID_REQUEST</b> on invalid <i>crt</i> , <b>GNUTLS_E_CONSTRAINT_ERROR</b> if the extension is incorrectly marked as critical (use a non-NULL <i>critical</i> to override), <b>GNUTLS_E_UNKNOWN_ALGORITHM</b> if the requested OID does not match (e.g., when using <b>GNUTLS_IA_OCSP_URI</b>), otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
