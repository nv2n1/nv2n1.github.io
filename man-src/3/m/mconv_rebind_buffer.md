---
title: "mconv_rebind_buffer(3)"
name: "mconv_rebind_buffer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_rebind_buffer/"
description: "mconv_rebind_buffer –"
---

<p>mconv_rebind_buffer –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MConverter* mconv_rebind_buffer (MConverter * converter, const unsigned char * buf, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Bind a buffer to a code converter. The <b>mconv_rebind_buffer()</b> function binds buffer area of <b>n</b> bytes pointed to by <b>buf</b> to code converter <b>converter</b>. Subsequent decodings and encodings are done to/from this newly bound buffer area.</p> <h2>RETURN VALUE</h2>
<p>This function always returns <b>converter</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mconv_rebind_stream()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
