---
title: "mtext_data(3)"
name: "mtext_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_data/"
description: "mtext_data –"
---

<p>mtext_data –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mtext_data (MText * mt, enum MTextFormat * fmt, int * nunits, int * pos_idx, int * unit_idx)</code></pre><h2>DESCRIPTION</h2>
<p>Get information about the text data in M-text. The <b>mtext_data()</b> function returns a pointer to the text data of M-text <b>mt</b>. If <b>fmt</b> is not NULL, the format of the text data is stored in it. If <b>nunits</b> is not NULL, the number of units of the text data is stored in it.</p>
<p>If <b>pos_idx</b> is not NULL and it points to a non-negative number, what it points to is a character position. In this case, the return value is a pointer to the text data of a character at that position.</p>
<p>Otherwise, if <b>unit_idx</b> is not NULL, it points to a unit position. In this case, the return value is a pointer to the text data of a character containing that unit.</p>
<p>The character position and unit position of the return value are stored in <b>pos_idx</b> and <b>unit_idx</b> respectively if they are not NULL.</p>

<ul> <li>If the format of the text data is MTEXT_FORMAT_US_ASCII or MTEXT_FORMAT_UTF_8, one unit is unsigned char.</li> <li>If the format is MTEXT_FORMAT_UTF_16LE or MTEXT_FORMAT_UTF_16BE, one unit is unsigned short.</li> <li>If the format is MTEXT_FORMAT_UTF_32LE or MTEXT_FORMAT_UTF_32BE, one unit is unsigned int.</li>
</ul>

 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
