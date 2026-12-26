---

title: "gnutls_srtp_get_profile_id(3)"
name: "gnutls_srtp_get_profile_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srtp_get_profile_id/"
description: "gnutls_srtp_get_profile_id – API function"
---

<p>gnutls_srtp_get_profile_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srtp_get_profile_id(const char * name, gnutls_srtp_profile_t * profile);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * name</dt> 
<dd>The name of the profile to look up</dd> 
<dt>gnutls_srtp_profile_t * profile</dt> 
<dd>Will hold the profile id</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function allows you to look up a profile based on a string.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p>
<p>Since 3.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
