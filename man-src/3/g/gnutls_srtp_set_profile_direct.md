---

title: "gnutls_srtp_set_profile_direct(3)"
name: "gnutls_srtp_set_profile_direct"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srtp_set_profile_direct/"
description: "gnutls_srtp_set_profile_direct – API function"
---

<p>gnutls_srtp_set_profile_direct – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srtp_set_profile_direct(gnutls_session_t session, const char * profiles, const char ** err_pos);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const char * profiles</dt> 
<dd>is a string that contains the supported SRTP profiles, separated by colons.</dd> 
<dt>const char ** err_pos</dt> 
<dd>In case of an error this will have the position in the string the error occurred, may be NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be used by both clients and servers, to declare what SRTP profiles they support, to negotiate with the peer.</p> <h2>RETURNS</h2>
<p>On syntax error <b>GNUTLS_E_INVALID_REQUEST</b> is returned, <b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p>
<p>Since 3.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
