---

title: "gnutls_x509_rdn_get_oid(3)"
name: "gnutls_x509_rdn_get_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_rdn_get_oid/"
description: "gnutls_x509_rdn_get_oid – API function"
---

<p>gnutls_x509_rdn_get_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_rdn_get_oid(const gnutls_datum_t * idn, unsigned indx, void * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * idn</dt> 
<dd>should contain a DER encoded RDN sequence</dd> 
<dt>unsigned indx</dt> 
<dd>Indicates which OID to return. Use 0 for the first one.</dd> 
<dt>void * buf</dt> 
<dd>a pointer to a structure to hold the peer's name OID</dd> 
<dt>size_t * buf_size</dt> 
<dd>holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the specified Object identifier, of the RDN sequence.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> is returned and * <i>buf_size</i> is updated if the provided buffer is not long enough, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
