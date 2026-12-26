---

title: "gnutls_x509_crl_get_dn_oid(3)"
name: "gnutls_x509_crl_get_dn_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_get_dn_oid/"
description: "gnutls_x509_crl_get_dn_oid – API function"
---

<p>gnutls_x509_crl_get_dn_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_get_dn_oid(gnutls_x509_crl_t crl, unsigned indx, void * oid, size_t * sizeof_oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a gnutls_x509_crl_t type</dd> 
<dt>unsigned indx</dt> 
<dd>Specifies which DN OID to send. Use (0) to get the first one.</dd> 
<dt>void * oid</dt> 
<dd>a pointer to store the OID (may be null)</dd> 
<dt>size_t * sizeof_oid</dt> 
<dd>initially holds the size of 'oid'</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the requested OID of the name of the CRL issuer, specified by the given index.</p>
<p>If oid is null then only the size will be filled.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the provided buffer is not long enough, and in that case the sizeof_oid will be updated with the required size. On success 0 is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
