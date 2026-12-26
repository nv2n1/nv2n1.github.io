---

title: "gnutls_x509_crq_get_key_id(3)"
name: "gnutls_x509_crq_get_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_key_id/"
description: "gnutls_x509_crq_get_key_id – API function"
---

<p>gnutls_x509_crq_get_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_key_id(gnutls_x509_crq_t crq, unsigned int flags, unsigned char * output_data, size_t * output_data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>a certificate of type <b>gnutls_x509_crq_t</b></dd> 
<dt>unsigned int flags</dt> 
<dd>should be one of the flags from <b>gnutls_keyid_flags_t</b></dd> 
<dt>unsigned char * output_data</dt> 
<dd>will contain the key ID</dd> 
<dt>size_t * output_data_size</dt> 
<dd>holds the size of output_data (and will be replaced by the actual size of parameters)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a unique ID that depends on the public key parameters. This ID can be used in checking whether a certificate corresponds to the given private key.</p>
<p>If the buffer provided is not long enough to hold the output, then * <i>output_data_size</i> is updated and GNUTLS_E_SHORT_MEMORY_BUFFER will be returned. The output will normally be a SHA-1 hash output, which is 20 bytes.</p> <h2>RETURNS</h2>
<p>In case of failure a negative error code will be returned, and 0 on success.</p> <h2>SINCE</h2>
<p>2.8.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
