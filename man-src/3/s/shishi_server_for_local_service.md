---
title: "shishi_server_for_local_service(3)"
name: "shishi_server_for_local_service"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_server_for_local_service/"
description: "shishi_server_for_local_service – API function"
---

<p>shishi_server_for_local_service – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
char * shishi_server_for_local_service(Shishi * handle, const char * service);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * service</dt> 
<dd>null terminated string with name of service, e.g., &quot;host&quot;.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Construct a service principal (e.g., &quot;imap/yxa.extuno.com&quot;) based on supplied service name (i.e., &quot;imap&quot;) and the system's hostname as returned by <b>hostname()</b> (i.e., &quot;yxa.extundo.com&quot;). The string must be deallocated by the caller.</p> <h2>RETURN VALUE</h2>
<p>Return newly allocated service name string.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
