---
title: "mconv_encode(3)"
name: "mconv_encode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_encode/"
description: "mconv_encode –"
---

<p>mconv_encode –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mconv_encode (MConverter * converter, MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Encode an M-text into a byte sequence. The <b>mconv_encode()</b> function encodes M-text <b>mt</b> and writes the resulting byte sequence into the buffer area or the stream that is currently bound to code converter <b>converter</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_encode()</b> returns the number of written bytes. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_IO<b>,</b> MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_rebind_buffer()</b>, <b>mconv_rebind_stream()</b>, <b>mconv_decode()</b>, <b>mconv_encode_range()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
