---
title: "mchar_decode(3)"
name: "mchar_decode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_decode/"
description: "mchar_decode –"
---

<p>mchar_decode –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mchar_decode (MSymbol charset_name, unsigned code)</code></pre><h2>DESCRIPTION</h2>
<p>Decode a code-point. The <b>mchar_decode()</b> function decodes code-point <b>code</b> in the charset represented by the symbol <b>charset_name</b> to get a character code.</p> <h2>RETURN VALUE</h2>
<p>If decoding was successful, <b>mchar_decode()</b> returns the decoded character code. Otherwise it returns -1.
</p> <h2>SEE ALSO</h2>
<p><b>mchar_encode()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
