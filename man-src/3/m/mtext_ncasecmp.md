---
title: "mtext_ncasecmp(3)"
name: "mtext_ncasecmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_ncasecmp/"
description: "mtext_ncasecmp –"
---

<p>mtext_ncasecmp –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_ncasecmp (MText * mt1, MText * mt2, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Compare initial parts of two M-texts ignoring cases. The <b>mtext_ncasecmp()</b> function is similar to <b>mtext_casecmp()</b>, but compares at most <b>n</b> characters from the beginning.</p> <h2>RETURN VALUE</h2>
<p>This function returns 1, 0, or -1 if <b>mt1</b> is found greater than, equal to, or less than <b>mt2</b>, respectively.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_cmp()</b>, <b>mtext_casecmp()</b>, <b>mtext_casecmp()</b> <b>mtext_compare()</b>, <b>mtext_case_compare()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
