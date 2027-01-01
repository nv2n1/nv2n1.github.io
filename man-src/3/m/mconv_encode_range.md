---
title: "mconv_encode_range(3)"
name: "mconv_encode_range"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_encode_range/"
description: "mconv_encode_range –"
---

<p>mconv_encode_range –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mconv_encode_range (MConverter * converter, MText * mt, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Encode a part of an M-text. The <b>mconv_encode_range()</b> function encodes the text between <b>from</b> (inclusive) and <b>to</b> (exclusive) in M-text <b>mt</b> and writes the resulting byte sequence into the buffer area or the stream that is currently bound to code converter <b>converter</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_encode_range()</b> returns the number of written bytes. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE<b>,</b> MERROR_IO, MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_rebind_buffer()</b>, <b>mconv_rebind_stream()</b>, <b>mconv_decode()</b>, <b>mconv_encode()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
