---
title: "mconv_decode_buffer(3)"
name: "mconv_decode_buffer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_decode_buffer/"
description: "mconv_decode_buffer –"
---

<p>mconv_decode_buffer –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mconv_decode_buffer (MSymbol name, const unsigned char * buf, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Decode a buffer area based on a coding system. The <b>mconv_decode_buffer()</b> function decodes <b>n</b> bytes of the buffer area pointed to by <b>buf</b> based on the coding system <b>name</b>. A temporary code converter for decoding is automatically created and freed.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_decode_buffer()</b> returns the resulting M-text. Otherwise it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_IO<b>,</b> MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_decode()</b>, <b>mconv_decode_stream()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
