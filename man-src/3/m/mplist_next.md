---
title: "mplist_next(3)"
name: "mplist_next"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_next/"
description: "mplist_next –"
---

<p>mplist_next –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_next (MPlist * plist)</code></pre><h2>DESCRIPTION</h2>
<p>Return the next sublist of a property list. The <b>mplist_next()</b> function returns a pointer to the sublist of property list <b>plist</b>, which begins at the second element in <b>plist</b>. If the length of <b>plist</b> is zero, it returns NULL.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
