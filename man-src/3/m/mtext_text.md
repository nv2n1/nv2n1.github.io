---
title: "mtext_text(3)"
name: "mtext_text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_text/"
description: "mtext_text –"
---

<p>mtext_text –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_text (MText * mt1, int pos, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Locate an M-text in another. The <b>mtext_text()</b> function finds the first occurrence of M-text <b>mt2</b> in M-text <b>mt1</b> after the position <b>pos</b> while ignoring difference of the text properties.</p> <h2>RETURN VALUE</h2>
<p>If <b>mt2</b> is found in <b>mt1</b>, <b>mtext_text()</b> returns the position of it first occurrence. Otherwise it returns -1. If <b>mt2</b> is empty, it returns 0.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
