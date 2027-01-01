---
title: "gsasl_callback(3)"
name: "gsasl_callback"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_callback/"
description: "gsasl_callback – API function"
---

<p>gsasl_callback – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_callback(Gsasl * ctx, Gsasl_session * sctx, Gsasl_property prop);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl * ctx</dt> 
<dd>handle received from <b>gsasl_init()</b>, may be NULL to derive it from <i>sctx</i> .</dd> 
<dt>Gsasl_session * sctx</dt> 
<dd>session handle.</dd> 
<dt>Gsasl_property prop</dt> 
<dd>enumerated value of Gsasl_property type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Invoke the application callback. The <i>prop</i> value indicate what the callback is expected to do. For example, for <b>GSASL_ANONYMOUS_TOKEN</b>, the function is expected to invoke gsasl_property_set( <i>SCTX</i> , <b>GSASL_ANONYMOUS_TOKEN</b>, &quot;token&quot;) where &quot;token&quot; is the anonymous token the application wishes the SASL mechanism to use. See the manual for the meaning of all parameters.</p>
<p>Return value: Returns whatever the application callback returns, or <b>GSASL_NO_CALLBACK</b> if no application was known.</p> <h2>SINCE</h2>
<p>0.2.0</p> <h2>REPORTING BUGS</h2>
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
