---
title: "mtext_property_end(3)"
name: "mtext_property_end"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_property_end/"
description: "mtext_property_end –"
---

<p>mtext_property_end –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_property_end (MTextProperty * prop)</code></pre><h2>DESCRIPTION</h2>
<p>Return the end position of a text property. The <b>mtext_property_end()</b> function returns the end position of text property <b>prop</b>. The end position is a character position of an M-text where <b>prop</b> ends. If <b>prop</b> is detached, it returns -1.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
