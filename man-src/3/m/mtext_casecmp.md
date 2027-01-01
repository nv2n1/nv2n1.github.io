---
title: "mtext_casecmp(3)"
name: "mtext_casecmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_casecmp/"
description: "mtext_casecmp –"
---

<p>mtext_casecmp –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_casecmp (MText * mt1, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Compare two M-texts ignoring cases. The <b>mtext_casecmp()</b> function is similar to <b>mtext_cmp()</b>, but ignores cases on comparison.</p> <h2>RETURN VALUE</h2>
<p>This function returns 1, 0, or -1 if <b>mt1</b> is found greater than, equal to, or less than <b>mt2</b>, respectively.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_cmp()</b>, <b>mtext_ncmp()</b>, <b>mtext_ncasecmp()</b> <b>mtext_compare()</b>, <b>mtext_case_compare()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
