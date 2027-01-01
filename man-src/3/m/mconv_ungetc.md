---
title: "mconv_ungetc(3)"
name: "mconv_ungetc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_ungetc/"
description: "mconv_ungetc –"
---

<p>mconv_ungetc –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mconv_ungetc (MConverter * converter, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Push a character back to a code converter. The <b>mconv_ungetc()</b> function pushes character <b>c</b> back to code converter <b>converter</b>. Any number of characters can be pushed back. The lastly pushed back character is firstly read by the subsequent <b>mconv_getc()</b> call. The characters pushed back are registered only in <b>converter</b>; they are not written to the input source. The internal status of <b>converter</b> is updated appropriately.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_ungetc()</b> returns <b>c</b>. Otherwise it returns EOF and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_CODING<b>,</b> MERROR_CHAR</p> <h2>SEE ALSO</h2>
<p><b>mconv_getc()</b>, <b>mconv_putc()</b>, <b>mconv_gets()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
