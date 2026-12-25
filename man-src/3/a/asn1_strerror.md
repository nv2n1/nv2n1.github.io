---

title: "asn1_strerror(3)"
name: "asn1_strerror"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_strerror/"
description: "asn1_strerror – API function"
---

<p>asn1_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
const char * asn1_strerror(int error);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int error</dt> 
<dd>is an error returned by a libtasn1 function.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns a string with a description of an error. This function is similar to strerror. The only difference is that it accepts an error (number) returned by a libtasn1 function.</p> <h2>RETURNS</h2>
<p>Pointer to static zero-terminated string describing error code.</p> <h2>SINCE</h2>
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
