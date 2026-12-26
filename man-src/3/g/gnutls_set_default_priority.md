---

title: "gnutls_set_default_priority(3)"
name: "gnutls_set_default_priority"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_set_default_priority/"
description: "gnutls_set_default_priority – API function"
---

<p>gnutls_set_default_priority – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_set_default_priority(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the default priority on the ciphers, key exchange methods, and macs. This is the recommended method of setting the defaults, in order to promote consistency between applications using GnuTLS, and to allow GnuTLS using applications to update settings in par with the library. For client applications which require maximum compatibility consider calling <b>gnutls_session_enable_compatibility_mode()</b> after this function.</p>
<p>For an application to specify additional options to priority string consider using <b>gnutls_set_default_priority_append()</b>.</p>
<p>To allow a user to override the defaults (e.g., when a user interface or configuration file is available), the functions <b>gnutls_priority_set_direct()</b> or <b>gnutls_priority_set()</b> can be used.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>SINCE</h2>
<p>2.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
