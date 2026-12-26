---

title: "gnutls_x509_dn_oid_name(3)"
name: "gnutls_x509_dn_oid_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_dn_oid_name/"
description: "gnutls_x509_dn_oid_name – API function"
---

<p>gnutls_x509_dn_oid_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
const char * gnutls_x509_dn_oid_name(const char * oid, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * oid</dt> 
<dd>holds an Object Identifier in a null terminated string</dd> 
<dt>unsigned int flags</dt> 
<dd>0 or GNUTLS_X509_DN_OID_*</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the name of a known DN OID. If <b>GNUTLS_X509_DN_OID_RETURN_OID</b> is specified this function will return the given OID if no descriptive name has been found.</p> <h2>RETURNS</h2>
<p>A null terminated string or NULL otherwise.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
