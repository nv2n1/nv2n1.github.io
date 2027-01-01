---
title: "mtext_character(3)"
name: "mtext_character"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_character/"
description: "mtext_character –"
---

<p>mtext_character –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_character (MText * mt, int from, int to, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Search a character in an M-text. The <b>mtext_character()</b> function searches M-text <b>mt</b> for character <b>c</b>. If <b>from</b> is less than <b>to</b>, the search begins at position <b>from</b> and goes forward but does not exceed (<b>to</b> - 1). Otherwise, the search begins at position (<b>from</b> - 1) and goes backward but does not exceed <b>to</b>. An invalid position specification is regarded as both <b>from</b> and <b>to</b> being 0.</p> <h2>RETURN VALUE</h2>
<p>If <b>c</b> is found, <b>mtext_character()</b> returns the position of its first occurrence. Otherwise it returns -1 without changing the external variable <b>merror_code</b>. If an error is detected, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_chr()</b>, <b>mtext_rchr()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
