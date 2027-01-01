---
title: "gsasl_init(3)"
name: "gsasl_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_init/"
description: "gsasl_init – API function"
---

<p>gsasl_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_init(Gsasl ** ctx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl ** ctx</dt> 
<dd>pointer to libgsasl handle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This functions initializes libgsasl. The handle pointed to by ctx is valid for use with other libgsasl functions iff this function is successful. It also register all builtin SASL mechanisms, using <b>gsasl_register()</b>.</p>
<p>Return value: GSASL_OK iff successful, otherwise <b>GSASL_MALLOC_ERROR</b>.</p> <h2>REPORTING BUGS</h2>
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
