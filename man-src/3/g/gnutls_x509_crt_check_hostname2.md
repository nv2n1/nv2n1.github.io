---

title: "gnutls_x509_crt_check_hostname2(3)"
name: "gnutls_x509_crt_check_hostname2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_check_hostname2/"
description: "gnutls_x509_crt_check_hostname2 – API function"
---

<p>gnutls_x509_crt_check_hostname2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
unsigned gnutls_x509_crt_check_hostname2(gnutls_x509_crt_t cert, const char * hostname, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain an gnutls_x509_crt_t type</dd> 
<dt>const char * hostname</dt> 
<dd>A null terminated string that contains a DNS name</dd> 
<dt>unsigned int flags</dt> 
<dd>gnutls_certificate_verify_flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check if the given certificate's subject matches the given hostname. This is a basic implementation of the matching described in RFC6125, and takes into account wildcards, and the DNSName/IPAddress subject alternative name PKIX extension.</p>
<p>IPv4 addresses are accepted by this function in the dotted-decimal format (e.g, ddd.ddd.ddd.ddd), and IPv6 addresses in the hexadecimal x:x:x:x:x:x:x:x format. For them the IPAddress subject alternative name extension is consulted. Previous versions to 3.6.0 of GnuTLS in case of a non-match would consult (in a non-standard extension) the DNSname and CN fields. This is no longer the case.</p>
<p>When the flag <b>GNUTLS_VERIFY_DO_NOT_ALLOW_WILDCARDS</b> is specified no wildcards are considered. Otherwise they are only considered if the domain name consists of three components or more, and the wildcard starts at the leftmost position. When the flag <b>GNUTLS_VERIFY_DO_NOT_ALLOW_IP_MATCHES</b> is specified, the input will be treated as a DNS name, and matching of textual IP addresses against the IPAddress part of the alternative name will not be allowed.</p>
<p>The function <b>gnutls_x509_crt_check_ip()</b> is available for matching IP addresses.</p> <h2>RETURNS</h2>
<p>non-zero for a successful match, and zero on failure.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
