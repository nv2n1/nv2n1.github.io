---
title: "mconv_decode_stream(3)"
name: "mconv_decode_stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_decode_stream/"
description: "mconv_decode_stream –"
---

<p>mconv_decode_stream –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mconv_decode_stream (MSymbol name, FILE * fp)</code></pre><h2>DESCRIPTION</h2>
<p>Decode a stream input based on a coding system. The <b>mconv_decode_stream()</b> function decodes the entire byte sequence read in from stream <b>fp</b> based on the coding system <b>name</b>. A code converter for decoding is automatically created and freed.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_decode_stream()</b> returns the resulting M-text. Otherwise it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_IO<b>,</b> MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_decode()</b>, <b>mconv_decode_buffer()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
