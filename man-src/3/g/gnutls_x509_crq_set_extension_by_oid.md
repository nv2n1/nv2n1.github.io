---
title: "gnutls_x509_crq_set_extension_by_oid(3)"
name: "gnutls_x509_crq_set_extension_by_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_set_extension_by_oid/"
description: "gnutls_x509_crq_set_extension_by_oid – API function"
---

<p>gnutls_x509_crq_set_extension_by_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_set_extension_by_oid(gnutls_x509_crq_t crq, const char * oid, const void * buf, size_t sizeof_buf, unsigned int critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>a certificate of type <b>gnutls_x509_crq_t</b></dd> 
<dt>const char * oid</dt> 
<dd>holds an Object Identifier in null terminated string</dd> 
<dt>const void * buf</dt> 
<dd>a pointer to a DER encoded data</dd> 
<dt>size_t sizeof_buf</dt> 
<dd>holds the size of <i>buf</i></dd> 
<dt>unsigned int critical</dt> 
<dd>should be non-zero if the extension is to be marked as critical</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set an the extension, by the specified OID, in the certificate request. The extension data should be binary data DER encoded.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
