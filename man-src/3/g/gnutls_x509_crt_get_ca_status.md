---

title: "gnutls_x509_crt_get_ca_status(3)"
name: "gnutls_x509_crt_get_ca_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_ca_status/"
description: "gnutls_x509_crt_get_ca_status – API function"
---

<p>gnutls_x509_crt_get_ca_status – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_ca_status(gnutls_x509_crt_t cert, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>unsigned int * critical</dt> 
<dd>will be non-zero if the extension is marked as critical</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return certificates CA status, by reading the basicConstraints X.509 extension (2.5.29.19). If the certificate is a CA a positive value will be returned, or (0) if the certificate does not have CA flag set.</p>
<p>Use <b>gnutls_x509_crt_get_basic_constraints()</b> if you want to read the pathLenConstraint field too.</p> <h2>RETURNS</h2>
<p>If the certificate is a CA a positive value will be returned, or (0) if the certificate does not have CA flag set. A negative error code may be returned in case of errors. If the certificate does not contain the basicConstraints extension GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE will be returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
