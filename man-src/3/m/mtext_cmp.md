---
title: "mtext_cmp(3)"
name: "mtext_cmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_cmp/"
description: "mtext_cmp –"
---

<p>mtext_cmp –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_cmp (MText * mt1, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Compare two M-texts character-by-character. The <b>mtext_cmp()</b> function compares M-texts <b>mt1</b> and <b>mt2</b> character by character.</p> <h2>RETURN VALUE</h2>
<p>This function returns 1, 0, or -1 if <b>mt1</b> is found greater than, equal to, or less than <b>mt2</b>, respectively. Comparison is based on character codes.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_ncmp()</b>, <b>mtext_casecmp()</b>, <b>mtext_ncasecmp()</b>, <b>mtext_compare()</b>, <b>mtext_case_compare()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
