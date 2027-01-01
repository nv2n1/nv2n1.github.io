---
title: "mconv_decode(3)"
name: "mconv_decode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_decode/"
description: "mconv_decode –"
---

<p>mconv_decode –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mconv_decode (MConverter * converter, MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Decode a byte sequence into an M-text. The <b>mconv_decode()</b> function decodes a byte sequence and appends the result at the end of M-text <b>mt</b>. The source byte sequence is taken from either the buffer area or the stream that is currently bound to <b>converter</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mconv_decode()</b> returns updated <b>mt</b>. Otherwise it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_IO<b>,</b> MERROR_CODING</p> <h2>SEE ALSO</h2>
<p><b>mconv_rebind_buffer()</b>, <b>mconv_rebind_stream()</b>, <b>mconv_encode()</b>, <b>mconv_encode_range()</b>, <b>mconv_decode_buffer()</b>, <b>mconv_decode_stream()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
