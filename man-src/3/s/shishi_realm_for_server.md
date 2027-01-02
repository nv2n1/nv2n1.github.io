---
title: "shishi_realm_for_server(3)"
name: "shishi_realm_for_server"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_realm_for_server/"
description: "shishi_realm_for_server – API function"
---

<p>shishi_realm_for_server – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
char * shishi_realm_for_server(Shishi * handle, char * server);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>char * server</dt> 
<dd>Hostname to find realm for.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Finds a realm for the host <i>server</i>, using various methods.</p>
<p>Currently this includes static configuration files, using the library call <b>shishi_realm_for_server_file()</b>, and DNS lookup using <b>shishi_realm_for_server_dns()</b>. They are attempted in the stated order. See the documentation of either function for more information.</p> <h2>RETURN VALUE</h2>
<p>Returns realm for the indicated host, or <b>NULL</b> if nothing is known about <i>server</i>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
