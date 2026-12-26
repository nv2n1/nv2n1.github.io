---

title: "gnutls_x509_othername_to_virtual(3)"
name: "gnutls_x509_othername_to_virtual"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_othername_to_virtual/"
description: "gnutls_x509_othername_to_virtual – API function"
---

<p>gnutls_x509_othername_to_virtual – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_othername_to_virtual(const char * oid, const gnutls_datum_t * othername, unsigned int * virt_type, gnutls_datum_t * virt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * oid</dt> 
<dd>The othername object identifier</dd> 
<dt>const gnutls_datum_t * othername</dt> 
<dd>The othername data</dd> 
<dt>unsigned int * virt_type</dt> 
<dd>GNUTLS_SAN_OTHERNAME_XXX</dd> 
<dt>gnutls_datum_t * virt</dt> 
<dd>allocated printable data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will parse and convert the othername data to a virtual type supported by gnutls.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.8</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
