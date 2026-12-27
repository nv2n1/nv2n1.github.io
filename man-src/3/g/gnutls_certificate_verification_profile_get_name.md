---
title: "gnutls_certificate_verification_profile_get_name(3)"
name: "gnutls_certificate_verification_profile_get_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_verification_profile_get_name/"
description: "gnutls_certificate_verification_profile_get_name – API function"
---

<p>gnutls_certificate_verification_profile_get_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
const char * gnutls_certificate_verification_profile_get_name(gnutls_certificate_verification_profiles_t id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_verification_profiles_t id</dt> 
<dd>is a profile ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a <b>gnutls_certificate_verification_profiles_t</b> value to a string.</p> <h2>RETURNS</h2>
<p>a string that contains the name of the specified profile or <b>NULL</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
