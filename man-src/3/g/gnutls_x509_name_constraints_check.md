---

title: "gnutls_x509_name_constraints_check(3)"
name: "gnutls_x509_name_constraints_check"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_name_constraints_check/"
description: "gnutls_x509_name_constraints_check – API function"
---

<p>gnutls_x509_name_constraints_check – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_name_constraints_check(gnutls_x509_name_constraints_t nc, gnutls_x509_subject_alt_name_t type, const gnutls_datum_t * name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_name_constraints_t nc</dt> 
<dd>the extracted name constraints</dd> 
<dt>gnutls_x509_subject_alt_name_t type</dt> 
<dd>the type of the constraint to check (of type gnutls_x509_subject_alt_name_t)</dd> 
<dt>const gnutls_datum_t * name</dt> 
<dd>the name to be checked</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check the provided name against the constraints in <br/> <i>nc</i> using the RFC5280 rules. Currently this function is limited to DNS names, emails and IP addresses (of type <b>GNUTLS_SAN_DNSNAME</b>, <b>GNUTLS_SAN_RFC822NAME</b> and <b>GNUTLS_SAN_IPADDRESS</b>).</p> <h2>RETURNS</h2>
<p>zero if the provided name is not acceptable, and non-zero otherwise.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
