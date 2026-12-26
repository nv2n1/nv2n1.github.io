---

title: "gnutls_x509_trust_list_remove_trust_file(3)"
name: "gnutls_x509_trust_list_remove_trust_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_remove_trust_file/"
description: "gnutls_x509_trust_list_remove_trust_file – API function"
---

<p>gnutls_x509_trust_list_remove_trust_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_remove_trust_file(gnutls_x509_trust_list_t list, const char * ca_file, gnutls_x509_crt_fmt_t type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>const char * ca_file</dt> 
<dd>A file containing a list of CAs</dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>The format of the certificates</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will remove the given certificate authorities from the trusted list, and add them into a block list when needed. PKCS 11 URLs are also accepted, instead of files, by this function.</p>
<p>See also <b>gnutls_x509_trust_list_remove_cas()</b>.</p> <h2>RETURNS</h2>
<p>The number of added elements is returned.</p> <h2>SINCE</h2>
<p>3.1.10</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
