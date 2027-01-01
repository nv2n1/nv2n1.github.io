---
title: "gsasl_saslprep(3)"
name: "gsasl_saslprep"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_saslprep/"
description: "gsasl_saslprep – API function"
---

<p>gsasl_saslprep – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_saslprep(const char * in, Gsasl_saslprep_flags flags, char ** out, int * stringpreprc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * in</dt> 
<dd>a UTF-8 encoded string.</dd> 
<dt>Gsasl_saslprep_flags flags</dt> 
<dd>any SASLprep flag, e.g., <b>GSASL_ALLOW_UNASSIGNED</b>.</dd> 
<dt>char ** out</dt> 
<dd>on exit, contains newly allocated output string.</dd> 
<dt>int * stringpreprc</dt> 
<dd>if non-NULL, will hold precise stringprep return code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prepare string using SASLprep. On success, the <i>out</i> variable must be deallocated by the caller.</p>
<p>Return value: Returns <b>GSASL_OK</b> on success, or <b>GSASL_SASLPREP_ERROR</b> on error.</p> <h2>SINCE</h2>
<p>0.2.3</p> <h2>REPORTING BUGS</h2>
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
