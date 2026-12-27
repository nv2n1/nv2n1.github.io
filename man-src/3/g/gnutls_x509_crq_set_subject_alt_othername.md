---
title: "gnutls_x509_crq_set_subject_alt_othername(3)"
name: "gnutls_x509_crq_set_subject_alt_othername"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_set_subject_alt_othername/"
description: "gnutls_x509_crq_set_subject_alt_othername – API function"
---

<p>gnutls_x509_crq_set_subject_alt_othername – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_set_subject_alt_othername(gnutls_x509_crq_t crq, const char * oid, const void * data, unsigned int data_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>a certificate request of type <b>gnutls_x509_crq_t</b></dd> 
<dt>const char * oid</dt> 
<dd>is the othername OID</dd> 
<dt>const void * data</dt> 
<dd>The data to be set</dd> 
<dt>unsigned int data_size</dt> 
<dd>The size of data to be set</dd> 
<dt>unsigned int flags</dt> 
<dd><b>GNUTLS_FSAN_SET</b> to clear previous data or <b>GNUTLS_FSAN_APPEND</b> to append.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the subject alternative name certificate extension. It can set the following types:</p>
<p>The values set must be binary values and must be properly DER encoded.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
