---
title: "gsasl_client_mechlist(3)"
name: "gsasl_client_mechlist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_client_mechlist/"
description: "gsasl_client_mechlist – API function"
---

<p>gsasl_client_mechlist – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_client_mechlist(Gsasl * ctx, char ** out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl * ctx</dt> 
<dd>libgsasl handle.</dd> 
<dt>char ** out</dt> 
<dd>newly allocated output character array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return a newly allocated string containing SASL names, separated by space, of mechanisms supported by the libgsasl client. <i>out</i> is allocated by this function, and it is the responsibility of caller to deallocate it.</p>
<p>Return value: Returns <b>GSASL_OK</b> if successful, or error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gsasl@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU SASL home page: https://www.gnu.org/software/gsasl/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gsasl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gsasl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gsasl</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/gsasl/manual/</b></dd>
</dl>
