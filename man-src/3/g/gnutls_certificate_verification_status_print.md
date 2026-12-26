---

title: "gnutls_certificate_verification_status_print(3)"
name: "gnutls_certificate_verification_status_print"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_verification_status_print/"
description: "gnutls_certificate_verification_status_print – API function"
---

<p>gnutls_certificate_verification_status_print – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_verification_status_print(unsigned int status, gnutls_certificate_type_t type, gnutls_datum_t * out, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int status</dt> 
<dd>The status flags to be printed</dd> 
<dt>gnutls_certificate_type_t type</dt> 
<dd>The certificate type</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>Newly allocated datum with (0) terminated string.</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will pretty print the status of a verification process -- eg. the one obtained by <b>gnutls_certificate_verify_peers3()</b>.</p>
<p>The output <i>out</i> needs to be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
