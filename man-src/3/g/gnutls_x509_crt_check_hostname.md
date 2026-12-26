---

title: "gnutls_x509_crt_check_hostname(3)"
name: "gnutls_x509_crt_check_hostname"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_check_hostname/"
description: "gnutls_x509_crt_check_hostname – API function"
---

<p>gnutls_x509_crt_check_hostname – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_check_hostname(gnutls_x509_crt_t cert, const char * hostname);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain an gnutls_x509_crt_t type</dd> 
<dt>const char * hostname</dt> 
<dd>A null terminated string that contains a DNS name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check if the given certificate's subject matches the given hostname. This is a basic implementation of the matching described in RFC6125, and takes into account wildcards, and the DNSName/IPAddress subject alternative name PKIX extension.</p>
<p>For details see also <b>gnutls_x509_crt_check_hostname2()</b>.</p> <h2>RETURNS</h2>
<p>non-zero for a successful match, and zero on failure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
