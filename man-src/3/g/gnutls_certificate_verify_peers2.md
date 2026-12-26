---

title: "gnutls_certificate_verify_peers2(3)"
name: "gnutls_certificate_verify_peers2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_verify_peers2/"
description: "gnutls_certificate_verify_peers2 – API function"
---

<p>gnutls_certificate_verify_peers2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_verify_peers2(gnutls_session_t session, unsigned int * status);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>unsigned int * status</dt> 
<dd>is the output of the verification</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify the peer's certificate and store the status in the <i>status</i> variable as a bitwise OR of gnutls_certificate_status_t values or zero if the certificate is trusted. Note that value in <i>status</i> is set only when the return value of this function is success (i.e, failure to trust a certificate does not imply a negative return value). The default verification flags used by this function can be overridden using <b>gnutls_certificate_set_verify_flags()</b>.</p>
<p>This function will take into account the stapled OCSP responses sent by the server, as well as the following X.509 certificate extensions: Name Constraints, Key Usage, and Basic Constraints (pathlen).</p>
<p>Note that you must also check the peer's name in order to check if the verified certificate belongs to the actual peer, see <b>gnutls_x509_crt_check_hostname()</b>, or use <b>gnutls_certificate_verify_peers3()</b>.</p>
<p>To avoid denial of service attacks some default upper limits regarding the certificate key size and chain size are set. To override them use <b>gnutls_certificate_set_verify_limits()</b>.</p>
<p>Note that when using raw public-keys verification will not work because there is no corresponding certificate body belonging to the raw key that can be verified. In that case this function will return <b>GNUTLS_E_INVALID_REQUEST</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) when the validation is performed, or a negative error code otherwise. A successful error code means that the <i>status</i> parameter must be checked to obtain the validation status.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
