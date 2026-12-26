---

title: "gnutls_x509_policies_get(3)"
name: "gnutls_x509_policies_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_policies_get/"
description: "gnutls_x509_policies_get – API function"
---

<p>gnutls_x509_policies_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_policies_get(gnutls_x509_policies_t policies, unsigned int seq, struct gnutls_x509_policy_st * policy);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_policies_t policies</dt> 
<dd>The policies</dd> 
<dt>unsigned int seq</dt> 
<dd>The index of the name to get</dd> 
<dt>struct gnutls_x509_policy_st * policy</dt> 
<dd>Will hold the policy</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a specific policy as stored in the <i>policies</i> type. The returned values should be treated as constant and valid for the lifetime of <i>policies</i> .</p>
<p>The any policy OID is available as the <b>GNUTLS_X509_OID_POLICY_ANY</b> macro.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the index is out of bounds, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
