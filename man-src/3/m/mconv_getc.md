---
title: "mconv_getc(3)"
name: "mconv_getc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_getc/"
description: "mconv_getc –"
---

<p>mconv_getc –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mconv_getc (MConverter * converter)</code></pre><h2>DESCRIPTION</h2>
<p>Read a character via a code converter. The <b>mconv_getc()</b> function reads one character from the buffer area or the stream that is currently bound to code converter <b>converter</b>. The decoder of <b>converter</b> is used to decode the byte sequence. The internal status of <b>converter</b> is updated appropriately.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_getc()</b> returns the character read in. If the input source reaches EOF, it returns EOF without changing the external variable <b>merror_code</b>. If an error is detected, it returns EOF and assigns an error code to <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_ungetc()</b>, <b>mconv_putc()</b>, <b>mconv_gets()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
