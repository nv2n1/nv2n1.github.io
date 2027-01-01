---
title: "gsasl_session_hook_set(3)"
name: "gsasl_session_hook_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_session_hook_set/"
description: "gsasl_session_hook_set – API function"
---

<p>gsasl_session_hook_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
void gsasl_session_hook_set(Gsasl_session * sctx, void * hook);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl_session * sctx</dt> 
<dd>libgsasl session handle.</dd> 
<dt>void * hook</dt> 
<dd>opaque pointer to application specific data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store application specific data in the libgsasl session handle.</p>
<p>The application data can be later (for instance, inside a callback) be retrieved by calling <b>gsasl_session_hook_get()</b>. This is normally used by the application to maintain a per-session state between the main program and callbacks.</p> <h2>SINCE</h2>
<p>0.2.14</p> <h2>REPORTING BUGS</h2>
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
