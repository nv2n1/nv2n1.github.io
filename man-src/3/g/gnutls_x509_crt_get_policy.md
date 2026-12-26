---

title: "gnutls_x509_crt_get_policy(3)"
name: "gnutls_x509_crt_get_policy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_policy/"
description: "gnutls_x509_crt_get_policy – API function"
---

<p>gnutls_x509_crt_get_policy – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_policy(gnutls_x509_crt_t crt, unsigned indx, struct gnutls_x509_policy_st * policy, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>This specifies which policy to return. Use (0) to get the first one.</dd> 
<dt>struct gnutls_x509_policy_st * policy</dt> 
<dd>A pointer to a policy structure.</dd> 
<dt>unsigned int * critical</dt> 
<dd>will be non-zero if the extension is marked as critical</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the certificate policy (extension 2.5.29.32) specified by the given index.</p>
<p>The policy returned by this function must be deinitialized by using <b>gnutls_x509_policy_release()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the extension is not present, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
