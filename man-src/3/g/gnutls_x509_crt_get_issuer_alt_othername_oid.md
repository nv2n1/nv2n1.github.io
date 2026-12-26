---

title: "gnutls_x509_crt_get_issuer_alt_othername_oid(3)"
name: "gnutls_x509_crt_get_issuer_alt_othername_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_issuer_alt_othername_oid/"
description: "gnutls_x509_crt_get_issuer_alt_othername_oid – API function"
---

<p>gnutls_x509_crt_get_issuer_alt_othername_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_issuer_alt_othername_oid(gnutls_x509_crt_t cert, unsigned int seq, void * ret, size_t * ret_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>unsigned int seq</dt> 
<dd>specifies the sequence number of the alt name (0 for the first one, 1 for the second etc.)</dd> 
<dt>void * ret</dt> 
<dd>is the place where the otherName OID will be copied to</dd> 
<dt>size_t * ret_size</dt> 
<dd>holds the size of ret.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the type OID of an otherName Subject Alternative Name, contained in the given certificate, and return the type as an enumerated element.</p>
<p>If <i>oid</i> is null then only the size will be filled. The <i>oid</i> returned will be null terminated, although <i>oid_size</i> will not account for the trailing null.</p>
<p>This function is only useful if <b>gnutls_x509_crt_get_issuer_alt_name()</b> returned <b>GNUTLS_SAN_OTHERNAME</b>.</p> <h2>RETURNS</h2>
<p>the alternative issuer name type on success, one of the enumerated gnutls_x509_subject_alt_name_t. For supported OIDs, it will return one of the virtual (GNUTLS_SAN_OTHERNAME_*) types, e.g. <b>GNUTLS_SAN_OTHERNAME_XMPP</b>, and <b>GNUTLS_SAN_OTHERNAME</b> for unknown OIDs. It will return <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if <br/> <i>ret_size</i> is not large enough to hold the value. In that case <br/> <i>ret_size</i> will be updated with the required size. If the certificate does not have an Alternative name with the specified sequence number and with the otherName type then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
