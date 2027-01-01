---
title: "mplist_find_by_value(3)"
name: "mplist_find_by_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_find_by_value/"
description: "mplist_find_by_value –"
---

<p>mplist_find_by_value –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_find_by_value (MPlist * plist, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Find a property of a specific value in a property list. The <b>mplist_find_by_value()</b> function searches property list <b>plist</b> from the beginning for a property whose value is <b>val</b>. If such a property is found, a sublist of <b>plist</b> whose first element is the found one is returned. Otherwise, NULL is returned.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
