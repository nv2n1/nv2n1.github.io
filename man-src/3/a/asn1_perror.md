---

title: "asn1_perror(3)"
name: "asn1_perror"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_perror/"
description: "asn1_perror – API function"
---

<p>asn1_perror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
void asn1_perror(int error);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int error</dt> 
<dd>is an error returned by a libtasn1 function.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prints a string to stderr with a description of an error. This function is like <b>perror()</b>. The only difference is that it accepts an error returned by a libtasn1 function.</p> <h2>SINCE</h2>
<p>1.6</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
