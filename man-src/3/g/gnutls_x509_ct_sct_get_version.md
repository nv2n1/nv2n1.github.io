---
title: "gnutls_x509_ct_sct_get_version(3)"
name: "gnutls_x509_ct_sct_get_version"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ct_sct_get_version/"
description: "gnutls_x509_ct_sct_get_version – API function"
---

<p>gnutls_x509_ct_sct_get_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ct_sct_get_version(gnutls_x509_ct_scts_t scts, unsigned idx, unsigned int * version_out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_ct_scts_t scts</dt> 
<dd>A list of SCTs</dd> 
<dt>unsigned idx</dt> 
<dd>The index of the target SCT in the list</dd> 
<dt>unsigned int * version_out</dt> 
<dd>The version of the target SCT.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function obtains the version of the SCT at the given position in the SCT list.</p>
<p>The version of that SCT will be placed on <i>version_out</i> .</p>
<p>Return : <b>GNUTLS_E_SUCCESS</b> (0) is returned on success, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if <i>idx</i> exceeds the number of SCTs in the list and <b>GNUTLS_E_INVALID_REQUEST</b> if the SCT's version is different than 1, as that's currently the only defined version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
