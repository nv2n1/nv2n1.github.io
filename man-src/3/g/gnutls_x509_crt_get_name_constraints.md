---

title: "gnutls_x509_crt_get_name_constraints(3)"
name: "gnutls_x509_crt_get_name_constraints"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_name_constraints/"
description: "gnutls_x509_crt_get_name_constraints – API function"
---

<p>gnutls_x509_crt_get_name_constraints – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_name_constraints(gnutls_x509_crt_t crt, gnutls_x509_name_constraints_t nc, unsigned int flags, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>gnutls_x509_name_constraints_t nc</dt> 
<dd>The nameconstraints intermediate type</dd> 
<dt>unsigned int flags</dt> 
<dd>zero or <b>GNUTLS_EXT_FLAG_APPEND</b></dd> 
<dt>unsigned int * critical</dt> 
<dd>the extension status</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return an intermediate type containing the name constraints of the provided CA certificate. That structure can be used in combination with <b>gnutls_x509_name_constraints_check()</b> to verify whether a server's name is in accordance with the constraints.</p>
<p>When the <i>flags</i> is set to <b>GNUTLS_EXT_FLAG_APPEND</b>, then if the <i>nc</i> structure is empty this function will behave identically as if the flag was not set. Otherwise if there are elements in the <i>nc</i> structure then the constraints will be merged with the existing constraints following RFC5280 p6.1.4 (excluded constraints will be appended, permitted will be intersected).</p>
<p>Note that <i>nc</i> must be initialized prior to calling this function.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the extension is not present, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
