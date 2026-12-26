---

title: "gnutls_x509_crt_set_subject_alt_name(3)"
name: "gnutls_x509_crt_set_subject_alt_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_subject_alt_name/"
description: "gnutls_x509_crt_set_subject_alt_name – API function"
---

<p>gnutls_x509_crt_set_subject_alt_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_subject_alt_name(gnutls_x509_crt_t crt, gnutls_x509_subject_alt_name_t type, const void * data, unsigned int data_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>gnutls_x509_subject_alt_name_t type</dt> 
<dd>is one of the gnutls_x509_subject_alt_name_t enumerations</dd> 
<dt>const void * data</dt> 
<dd>The data to be set</dd> 
<dt>unsigned int data_size</dt> 
<dd>The size of data to be set</dd> 
<dt>unsigned int flags</dt> 
<dd>GNUTLS_FSAN_SET to clear previous data or GNUTLS_FSAN_APPEND to append.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the subject alternative name certificate extension. It can set the following types: <b>GNUTLS_SAN_DNSNAME</b> as a text string, <b>GNUTLS_SAN_RFC822NAME</b> as a text string, <b>GNUTLS_SAN_URI</b> as a text string, <b>GNUTLS_SAN_IPADDRESS</b> as a binary IP address (4 or 16 bytes), <b>GNUTLS_SAN_OTHERNAME_XMPP</b> as a UTF8 string (since 3.5.0).</p>
<p>Since version 3.5.7 the <b>GNUTLS_SAN_RFC822NAME</b>, <b>GNUTLS_SAN_DNSNAME</b>, and <b>GNUTLS_SAN_OTHERNAME_XMPP</b> are converted to ACE format when necessary.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
