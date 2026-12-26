---

title: "gnutls_x509_crq_get_key_purpose_oid(3)"
name: "gnutls_x509_crq_get_key_purpose_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_key_purpose_oid/"
description: "gnutls_x509_crq_get_key_purpose_oid – API function"
---

<p>gnutls_x509_crq_get_key_purpose_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_key_purpose_oid(gnutls_x509_crq_t crq, unsigned indx, void * oid, size_t * sizeof_oid, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>This specifies which OID to return, use (0) to get the first one</dd> 
<dt>void * oid</dt> 
<dd>a pointer to store the OID (may be <b>NULL</b>)</dd> 
<dt>size_t * sizeof_oid</dt> 
<dd>initially holds the size of <i>oid</i></dd> 
<dt>unsigned int * critical</dt> 
<dd>output variable with critical flag, may be <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the key purpose OIDs of the Certificate specified by the given index. These are stored in the Extended Key Usage extension (2.5.29.37). See the GNUTLS_KP_* definitions for human readable names.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the provided buffer is not long enough, and in that case the * <i>sizeof_oid</i> will be updated with the required size. On success 0 is returned.</p> <h2>SINCE</h2>
<p>2.8.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
