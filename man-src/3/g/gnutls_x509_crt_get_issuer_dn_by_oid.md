---

title: "gnutls_x509_crt_get_issuer_dn_by_oid(3)"
name: "gnutls_x509_crt_get_issuer_dn_by_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_issuer_dn_by_oid/"
description: "gnutls_x509_crt_get_issuer_dn_by_oid – API function"
---

<p>gnutls_x509_crt_get_issuer_dn_by_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_issuer_dn_by_oid(gnutls_x509_crt_t cert, const char * oid, unsigned indx, unsigned int raw_flag, void * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>const char * oid</dt> 
<dd>holds an Object Identified in null terminated string</dd> 
<dt>unsigned indx</dt> 
<dd>In case multiple same OIDs exist in the RDN, this specifies which to send. Use (0) to get the first one.</dd> 
<dt>unsigned int raw_flag</dt> 
<dd>If non-zero returns the raw DER data of the DN part.</dd> 
<dt>void * buf</dt> 
<dd>a pointer to a structure to hold the name (may be null)</dd> 
<dt>size_t * buf_size</dt> 
<dd>initially holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the part of the name of the Certificate issuer specified by the given OID. The output, if the raw flag is not used, will be encoded as described in RFC4514. Thus a string that is ASCII or UTF-8 encoded, depending on the certificate data.</p>
<p>Some helper macros with popular OIDs can be found in gnutls/x509.h If raw flag is (0), this function will only return known OIDs as text. Other OIDs will be DER encoded, as described in RFC4514 -- in hex format with a '#' prefix. You can check about known OIDs using <b>gnutls_x509_dn_oid_known()</b>.</p>
<p>If <i>buf</i> is null then only the size will be filled. If the <i>raw_flag</i> is not specified the output is always null terminated, although the <br/> <i>buf_size</i> will not include the null character.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the provided buffer is not long enough, and in that case the <i>buf_size</i> will be updated with the required size. <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if there are no data in the current index. On success 0 is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
