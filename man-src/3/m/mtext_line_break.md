---
title: "mtext_line_break(3)"
name: "mtext_line_break"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_line_break/"
description: "mtext_line_break –"
---

<p>mtext_line_break –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_line_break (MText * mt, int pos, int option, int * after)</code></pre><h2>DESCRIPTION</h2>
<p>Find a linebreak postion of an M-text. The <b>mtext_line_break()</b> function checks if position <b>pos</b> is a proper linebreak position of an M-text <b>mt</b> according to the algorithm of The Unicode Standard 4.0 UAX#14. It so, it returns <b>pos</b>. Otherwise, it returns a proper linebreak position before <b>pos</b>.</p>
<p>If <b>option</b> is nonzero, it controls the algorithm by logical-or of the members of <b>MTextLineBreakOption</b>.</p>
<p>If <b>after</b> is not NULL, a proper linebreak position after <b>pos</b> is stored there.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
