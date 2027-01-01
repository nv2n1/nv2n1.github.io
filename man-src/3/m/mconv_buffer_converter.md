---
title: "mconv_buffer_converter(3)"
name: "mconv_buffer_converter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_buffer_converter/"
description: "mconv_buffer_converter –"
---

<p>mconv_buffer_converter –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MConverter* mconv_buffer_converter (MSymbol name, const unsigned char * buf, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Create a code converter bound to a buffer. The <b>mconv_buffer_converter()</b> function creates a pointer to a code converter for coding system <b>name</b>. The code converter is bound to buffer area of <b>n</b> bytes pointed to by <b>buf</b>. Subsequent decodings and encodings are done to/from this buffer area.</p>
<p><b>name</b> can be <b>Mnil</b>. In this case, a coding system associated with the current locale (LC_CTYPE) is used.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_buffer_converter()</b> returns the created code converter. Otherwise it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_SYMBOL<b>,</b> MERROR_CODING</p>
<p><b>See Also:</b></p>

<p><b>mconv_stream_converter()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
