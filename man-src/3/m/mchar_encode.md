---
title: "mchar_encode(3)"
name: "mchar_encode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_encode/"
description: "mchar_encode –"
---

<p>mchar_encode –</p>

 <h2>SYNOPSIS</h2>
<pre><code>unsigned mchar_encode (MSymbol charset_name, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Encode a character code. The <b>mchar_encode()</b> function encodes character code <b>c</b> to get a code-point in the charset represented by the symbol <b>charset_name</b>.</p> <h2>RETURN VALUE</h2>
<p>If encoding was successful, <b>mchar_encode()</b> returns the encoded code-point. Otherwise it returns <b>MCHAR_INVALID_CODE</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mchar_decode()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
