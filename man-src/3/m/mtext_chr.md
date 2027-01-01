---
title: "mtext_chr(3)"
name: "mtext_chr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_chr/"
description: "mtext_chr –"
---

<p>mtext_chr –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_chr (MText * mt, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Return the position of the first occurrence of a character in an M-text. The <b>mtext_chr()</b> function searches M-text <b>mt</b> for character <b>c</b>. The search starts from the beginning of <b>mt</b> and goes toward the end.</p> <h2>RETURN VALUE</h2>
<p>If <b>c</b> is found, <b>mtext_chr()</b> returns its position; otherwise it returns -1.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_rchr()</b>, <b>mtext_character()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
