---
title: "mdebug_dump_mtext(3)"
name: "mdebug_dump_mtext"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdebug_dump_mtext/"
description: "mdebug_dump_mtext –"
---

<p>mdebug_dump_mtext –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mdebug_dump_mtext (MText * mt, int indent, int fullp)</code></pre><h2>DESCRIPTION</h2>
<p>Dump an M-text. The <b>mdebug_dump_mtext()</b> function prints the M-text <b>mt</b> in a human readable way to the stderr or to what specified by the environment variable MDEBUG_OUTPUT_FILE. <b>indent</b> specifies how many columns to indent the lines but the first one. If <b>fullp</b> is zero, this function prints only a character code sequence. Otherwise, it prints the internal byte sequence and text properties as well.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b>mt</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
