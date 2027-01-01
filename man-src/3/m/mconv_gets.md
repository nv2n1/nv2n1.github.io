---
title: "mconv_gets(3)"
name: "mconv_gets"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_gets/"
description: "mconv_gets –"
---

<p>mconv_gets –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mconv_gets (MConverter * converter, MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Read a line using a code converter. The <b>mconv_gets()</b> function reads one line from the buffer area or the stream that is currently bound to code converter <b>converter</b>. The decoder of <b>converter</b> is used for decoding. The decoded character sequence is appended at the end of M-text <b>mt</b>. The final newline character in the original byte sequence is not appended. The internal status of <b>converter</b> is updated appropriately.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_gets()</b> returns the modified <b>mt</b>. If it encounters EOF without reading a single character, it returns <b>mt</b> without changing it. If an error is detected, it returns NULL and assigns an error code to <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_getc()</b>, <b>mconv_ungetc()</b>, <b>mconv_putc()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
