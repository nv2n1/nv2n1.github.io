---
title: "shishi_x509cert_default_file_set(3)"
name: "shishi_x509cert_default_file_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_x509cert_default_file_set/"
description: "shishi_x509cert_default_file_set – API function"
---

<p>shishi_x509cert_default_file_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_x509cert_default_file_set(Shishi * handle, const char * x509certfile);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>const char * x509certfile</dt> 
<dd>string with new default x509 client certificate file name, or NULL to reset to default.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the default X.509 client certificate filename used in the library. The certificate is used during TLS connections with the KDC to authenticate the client. The string is copied into the library, so you can dispose of the variable immediately after calling this function.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
