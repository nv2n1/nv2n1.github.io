---
title: "shishi_krberror_message(3)"
name: "shishi_krberror_message"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_krberror_message/"
description: "shishi_krberror_message – API function"
---

<p>shishi_krberror_message – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_krberror_message(Shishi * handle, Shishi_asn1 krberror);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 krberror</dt> 
<dd>KRB-ERROR structure with error code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract error code (see <b>shishi_krberror_errorcode_fast()</b>) and return error message (see <b>shishi_krberror_errorcode_message()</b>).</p> <h2>RETURN VALUE</h2>
<p>Return a string describing error code. This function will always return a string even if the error code isn't known.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
