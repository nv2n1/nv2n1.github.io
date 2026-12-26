---

title: "gnutls_x509_crt_get_issuer_alt_name2(3)"
name: "gnutls_x509_crt_get_issuer_alt_name2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_issuer_alt_name2/"
description: "gnutls_x509_crt_get_issuer_alt_name2 – API function"
---

<p>gnutls_x509_crt_get_issuer_alt_name2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_issuer_alt_name2(gnutls_x509_crt_t cert, unsigned int seq, void * ian, size_t * ian_size, unsigned int * ian_type, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>unsigned int seq</dt> 
<dd>specifies the sequence number of the alt name (0 for the first one, 1 for the second etc.)</dd> 
<dt>void * ian</dt> 
<dd>is the place where the alternative name will be copied to</dd> 
<dt>size_t * ian_size</dt> 
<dd>holds the size of ret.</dd> 
<dt>unsigned int * ian_type</dt> 
<dd>holds the type of the alternative name (one of gnutls_x509_subject_alt_name_t).</dd> 
<dt>unsigned int * critical</dt> 
<dd>will be non-zero if the extension is marked as critical (may be null)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the alternative names, contained in the given certificate. It is the same as <b>gnutls_x509_crt_get_issuer_alt_name()</b> except for the fact that it will return the type of the alternative name in <i>ian_type</i> even if the function fails for some reason (i.e. the buffer provided is not enough).</p> <h2>RETURNS</h2>
<p>the alternative issuer name type on success, one of the enumerated <b>gnutls_x509_subject_alt_name_t</b>. It will return <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if <i>ian_size</i> is not large enough to hold the value. In that case <i>ian_size</i> will be updated with the required size. If the certificate does not have an Alternative name with the specified sequence number then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
