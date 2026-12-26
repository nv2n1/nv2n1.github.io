---

title: "gnutls_x509_name_constraints_add_excluded(3)"
name: "gnutls_x509_name_constraints_add_excluded"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_name_constraints_add_excluded/"
description: "gnutls_x509_name_constraints_add_excluded – API function"
---

<p>gnutls_x509_name_constraints_add_excluded – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_name_constraints_add_excluded(gnutls_x509_name_constraints_t nc, gnutls_x509_subject_alt_name_t type, const gnutls_datum_t * name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_name_constraints_t nc</dt> 
<dd>The nameconstraints</dd> 
<dt>gnutls_x509_subject_alt_name_t type</dt> 
<dd>The type of the constraints</dd> 
<dt>const gnutls_datum_t * name</dt> 
<dd>The data of the constraints</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add a name constraint to the list of excluded constraints. The constraints <i>type</i> can be any of the following types: <b>GNUTLS_SAN_DNSNAME</b>, <b>GNUTLS_SAN_RFC822NAME</b>, <b>GNUTLS_SAN_DN</b>, <b>GNUTLS_SAN_URI</b>, <b>GNUTLS_SAN_IPADDRESS</b>. For the latter, an IP address in network byte order is expected, followed by its network mask (which is 4 bytes in IPv4 or 16-bytes in IPv6).</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
