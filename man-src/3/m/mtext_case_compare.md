---
title: "mtext_case_compare(3)"
name: "mtext_case_compare"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_case_compare/"
description: "mtext_case_compare –"
---

<p>mtext_case_compare –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_case_compare (MText * mt1, int from1, int to1, MText * mt2, int from2, int to2)</code></pre><h2>DESCRIPTION</h2>
<p>Compare specified regions of two M-texts ignoring cases. The <b>mtext_case_compare()</b> function compares two M-texts <b>mt1</b> and <b>mt2</b>, character-by-character, ignoring cases. The compared regions are between <b>from1</b> and <b>to1</b> in <b>mt1</b> and <b>from2</b> to <b>to2</b> in MT2. <b>from1</b> and <b>from2</b> are inclusive, <b>to1</b> and <b>to2</b> are exclusive. <b>from1</b> being equal to <b>to1</b> (or <b>from2</b> being equal to <b>to2</b>) means an M-text of length zero. An invalid region specification is regarded as both <b>from1</b> and <b>to1</b> (or <b>from2</b> and <b>to2</b>) being 0.</p> <h2>RETURN VALUE</h2>
<p>This function returns 1, 0, or -1 if <b>mt1</b> is found greater than, equal to, or less than <b>mt2</b>, respectively. Comparison is based on character codes.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_cmp()</b>, <b>mtext_ncmp()</b>, <b>mtext_casecmp()</b>, <b>mtext_ncasecmp()</b>, <b>mtext_compare()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
