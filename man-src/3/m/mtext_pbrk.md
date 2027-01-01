---
title: "mtext_pbrk(3)"
name: "mtext_pbrk"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_pbrk/"
description: "mtext_pbrk –"
---

<p>mtext_pbrk –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_pbrk (MText * mt, MText * accept)</code></pre><h2>DESCRIPTION</h2>
<p>Search an M-text for any of a set of characters. The <b>mtext_pbrk()</b> function locates the first occurrence in M-text <b>mt1</b> of any of the characters in M-text <b>mt2</b>.</p> <h2>RETURN VALUE</h2>
<p>This function returns the position in <b>mt1</b> of the found character. If no such character is found, it returns -1.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
