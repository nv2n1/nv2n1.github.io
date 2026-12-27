---
title: "gnutls_set_default_priority_append(3)"
name: "gnutls_set_default_priority_append"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_set_default_priority_append/"
description: "gnutls_set_default_priority_append – API function"
---

<p>gnutls_set_default_priority_append – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_set_default_priority_append(gnutls_session_t session, const char * add_prio, const char ** err_pos, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const char * add_prio</dt> 
<dd>is a string describing priorities to be appended to default</dd> 
<dt>const char ** err_pos</dt> 
<dd>In case of an error this will have the position in the string the error occurred</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the default priority on the ciphers, key exchange methods, and macs with the additional options in <i>add_prio</i> . This is the recommended method of setting the defaults when only few additional options are to be added. This promotes consistency between applications using GnuTLS, and allows GnuTLS using applications to update settings in par with the library.</p>
<p>The <i>add_prio</i> string should start as a normal priority string, e.g., with ':'.</p>
<p>To allow a user to override the defaults (e.g., when a user interface or configuration file is available), the functions <b>gnutls_priority_set_direct()</b> or <b>gnutls_priority_set()</b> can be used.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
