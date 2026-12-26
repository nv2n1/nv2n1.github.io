---

title: "gnutls_priority_certificate_type_list(3)"
name: "gnutls_priority_certificate_type_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_certificate_type_list/"
description: "gnutls_priority_certificate_type_list – API function"
---

<p>gnutls_priority_certificate_type_list – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_priority_certificate_type_list(gnutls_priority_t pcache, const unsigned int ** list);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_priority_t pcache</dt> 
<dd>is a <b>gnutls_priority_t</b> type.</dd> 
<dt>const unsigned int ** list</dt> 
<dd>will point to an integer list</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get a list of available certificate types in the priority structure.</p>
<p>As of version 3.6.4 this function is an alias for gnutls_priority_certificate_type_list2 with the target parameter set to: - GNUTLS_CTYPE_SERVER, if the <b>SERVER_PRECEDENCE</b> option is set - GNUTLS_CTYPE_CLIENT, otherwise.</p> <h2>RETURNS</h2>
<p>the number of certificate types, or an error code.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
