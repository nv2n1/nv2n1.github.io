---

title: "idna_to_unicode_lzlz(3)"
name: "idna_to_unicode_lzlz"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idna_to_unicode_lzlz/"
description: "idna_to_unicode_lzlz – API function"
---

<p>idna_to_unicode_lzlz – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idna.h&gt;
int idna_to_unicode_lzlz(const char * input, char ** output, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * input</dt> 
<dd>zero-terminated string encoded in the current locale's character set.</dd> 
<dt>char ** output</dt> 
<dd>pointer to newly allocated output string encoded in the current locale's character set.</dd> 
<dt>int flags</dt> 
<dd>an <b>Idna_flags</b> value, e.g., <b>IDNA_ALLOW_UNASSIGNED</b> or <b>IDNA_USE_STD3_ASCII_RULES</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert possibly ACE encoded domain name in the locale's character set into a string encoded in the current locale's character set. The domain name may contain several labels, separated by dots. The output buffer must be deallocated by the caller.</p>
<p>Return value: Returns <b>IDNA_SUCCESS</b> on success, or error code.</p> <h2>REPORTING BUGS</h2>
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
