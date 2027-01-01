---
title: "mtext_search(3)"
name: "mtext_search"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_search/"
description: "mtext_search –"
---

<p>mtext_search –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_search (MText * mt1, int from, int to, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Locate an M-text in a specific range of another. The <b>mtext_search()</b> function searches for the first occurrence of M-text <b>mt2</b> in M-text <b>mt1</b> in the region <b>from</b> and <b>to</b> while ignoring difference of the text properties. If <b>from</b> is less than <b>to</b>, the forward search starts from <b>from</b>, otherwise the backward search starts from <b>to</b>.</p> <h2>RETURN VALUE</h2>
<p>If <b>mt2</b> is found in <b>mt1</b>, <b>mtext_search()</b> returns the position of the first occurrence. Otherwise it returns -1. If <b>mt2</b> is empty, it returns 0.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
