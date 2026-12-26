---

title: "gnutls_x509_crq_get_attribute_by_oid(3)"
name: "gnutls_x509_crq_get_attribute_by_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_attribute_by_oid/"
description: "gnutls_x509_crq_get_attribute_by_oid – API function"
---

<p>gnutls_x509_crq_get_attribute_by_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_attribute_by_oid(gnutls_x509_crq_t crq, const char * oid, unsigned indx, void * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>const char * oid</dt> 
<dd>holds an Object Identifier in null-terminated string</dd> 
<dt>unsigned indx</dt> 
<dd>In case multiple same OIDs exist in the attribute list, this specifies which to get, use (0) to get the first one</dd> 
<dt>void * buf</dt> 
<dd>a pointer to a structure to hold the attribute data (may be <b>NULL</b>)</dd> 
<dt>size_t * buf_size</dt> 
<dd>initially holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the attribute in the certificate request specified by the given Object ID. The attribute will be DER encoded.</p>
<p>Attributes in a certificate request is an optional set of data appended to the request. Their interpretation depends on the CA policy.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
