---
title: "mconv_putc(3)"
name: "mconv_putc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_putc/"
description: "mconv_putc –"
---

<p>mconv_putc –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mconv_putc (MConverter * converter, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Write a character via a code converter. The <b>mconv_putc()</b> function writes character <b>c</b> to the buffer area or the stream that is currently bound to code converter <b>converter</b>. The encoder of <b>converter</b> is used to encode the character. The number of bytes actually written is set to the nbytes member of <b>converter</b>. The internal status of <b>converter</b> is updated appropriately.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_putc()</b> returns <b>c</b>. If an error is detected, it returns EOF and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_CODING<b>,</b> MERROR_IO, MERROR_CHAR</p> <h2>SEE ALSO</h2>
<p><b>mconv_getc()</b>, <b>mconv_ungetc()</b>, <b>mconv_gets()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
