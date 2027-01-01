---
title: "mplist_pop(3)"
name: "mplist_pop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_pop/"
description: "mplist_pop –"
---

<p>mplist_pop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mplist_pop (MPlist * plist)</code></pre><h2>DESCRIPTION</h2>
<p>Remove a property at the beginning of a property list. The <b>mplist_pop()</b> function removes a property at the beginning of property list <b>plist</b>. As a result, the second key and value of the <b>plist</b> become the first ones.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, this function return the value of the just popped property. Otherwise, it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
