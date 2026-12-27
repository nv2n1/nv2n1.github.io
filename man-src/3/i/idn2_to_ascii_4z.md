---
title: "idn2_to_ascii_4z(3)"
name: "idn2_to_ascii_4z"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_to_ascii_4z/"
description: "idn2_to_ascii_4z – API function"
---

<p>idn2_to_ascii_4z – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
int idn2_to_ascii_4z(const uint32_t * input, char ** output, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * input</dt> 
<dd>zero terminated input Unicode (UCS-4) string.</dd> 
<dt>char ** output</dt> 
<dd>pointer to newly allocated zero-terminated output string.</dd> 
<dt>int flags</dt> 
<dd>optional <b>idn2_flags</b> to modify behaviour.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert UCS-4 domain name to ASCII string using the IDNA2008 rules. The domain name may contain several labels, separated by dots. The output buffer must be deallocated by the caller.</p>
<p>The default behavior of this function (when flags are zero) is to apply the IDNA2008 rules without the TR46 amendments. As the TR46 non-transitional processing is nowadays ubiquitous, when unsure, it is recommended to call this function with the <b>IDN2_NONTRANSITIONAL</b> and the <b>IDN2_NFC_INPUT</b> flags for compatibility with other software.</p>
<p>Return value: Returns <b>IDN2_OK</b> on success, or error code.</p> <h2>SINCE</h2>
<p>2.0.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> Libidn2 home page: https://www.gnu.org/software/libidn2/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2025 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn2</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/libidn2/manual/</b></dd>
</dl>
