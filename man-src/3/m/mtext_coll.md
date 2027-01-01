---
title: "mtext_coll(3)"
name: "mtext_coll"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_coll/"
description: "mtext_coll –"
---

<p>mtext_coll –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_coll (MText * mt1, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Compare two M-texts using the current locale. The <b>mtext_coll()</b> function compares the two M-texts <b>mt1</b> and <b>mt2</b>. It returns an integer less than, equal to, or greater than zero if <b>mt1</b> is found, respectively, to be less than, to match, or to be greater than <b>mt2</b>. The comparison is based on texts as appropriate for the current locale (LC_COLLATE).</p>
<p>This function makes use of information that is automatically cached in the M-texts as a text property. So, the second call of this function with <b>mt1</b> or <b>mt2</b> finishes faster than the first call.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
