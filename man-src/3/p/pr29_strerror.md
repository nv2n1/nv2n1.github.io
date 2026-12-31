---
title: "pr29_strerror(3)"
name: "pr29_strerror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pr29_strerror/"
description: "pr29_strerror – API function"
---

<p>pr29_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pr29.h&gt;
const char * pr29_strerror(Pr29_rc rc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Pr29_rc rc</dt> 
<dd>an <b>Pr29_rc</b> return code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a return code integer to a text string. This string can be used to output a diagnostic message to the user.</p> <h2>PR29_SUCCESS</h2>
<p>Successful operation. This value is guaranteed to always be zero, the remaining ones are only guaranteed to hold non-zero values, for logical comparison purposes.</p> <h2>PR29_PROBLEM</h2>
<p>A problem sequence was encountered.</p> <h2>PR29_STRINGPREP_ERROR</h2>
<p>The character set conversion failed (only for <b>pr29_8z()</b>).</p>
<p>Return value: Returns a pointer to a statically allocated string containing a description of the error with the return code <i>rc</i> .</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU Libidn home page: https://www.gnu.org/software/libidn/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/manual/</b></dd>
</dl>
