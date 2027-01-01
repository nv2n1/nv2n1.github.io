---
title: "mconv_rebind_stream(3)"
name: "mconv_rebind_stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_rebind_stream/"
description: "mconv_rebind_stream –"
---

<p>mconv_rebind_stream –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MConverter* mconv_rebind_stream (MConverter * converter, FILE * fp)</code></pre><h2>DESCRIPTION</h2>
<p>Bind a stream to a code converter. The <b>mconv_rebind_stream()</b> function binds stream <b>fp</b> to code converter <b>converter</b>. Following decodings and encodings are done to/from this newly bound stream.</p> <h2>RETURN VALUE</h2>
<p>This function always returns <b>converter</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mconv_rebind_buffer()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
