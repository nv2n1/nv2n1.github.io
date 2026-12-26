---

title: "gnutls_x509_rdn_get(3)"
name: "gnutls_x509_rdn_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_rdn_get/"
description: "gnutls_x509_rdn_get – API function"
---

<p>gnutls_x509_rdn_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_rdn_get(const gnutls_datum_t * idn, char * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * idn</dt> 
<dd>should contain a DER encoded RDN sequence</dd> 
<dt>char * buf</dt> 
<dd>a pointer to a structure to hold the peer's name</dd> 
<dt>size_t * buf_size</dt> 
<dd>holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the name of the given RDN sequence. The name will be in the form &quot;C=xxxx,O=yyyy,CN=zzzz&quot; as described in RFC4514.</p>
<p>This function does not output a fully RFC4514 compliant string, if that is required see <b>gnutls_x509_rdn_get2()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> is returned and * <i>buf_size</i> is updated if the provided buffer is not long enough, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
