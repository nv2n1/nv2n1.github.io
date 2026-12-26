---

title: "gnutls_x509_policy_release(3)"
name: "gnutls_x509_policy_release"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_policy_release/"
description: "gnutls_x509_policy_release – API function"
---

<p>gnutls_x509_policy_release – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_x509_policy_release(struct gnutls_x509_policy_st * policy);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>struct gnutls_x509_policy_st * policy</dt> 
<dd>a certificate policy</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will deinitialize all memory associated with the provided <br/> <i>policy</i> . The policy is allocated using <b>gnutls_x509_crt_get_policy()</b>.</p> <h2>SINCE</h2>
<p>3.1.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
