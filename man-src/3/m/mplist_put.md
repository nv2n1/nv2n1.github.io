---
title: "mplist_put(3)"
name: "mplist_put"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_put/"
description: "mplist_put –"
---

<p>mplist_put –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_put (MPlist * plist, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Set the value of a property in a property list. The <b>mplist_put()</b> function searches property list <b>plist</b> from the beginning for a property whose key is <b>key</b>. If such a property is found, its value is changed to <b>value</b>. Otherwise, a new property whose key is <b>key</b> and value is <b>value</b> is appended at the end of <b>plist</b>. See the documentation of <b>mplist_add()</b> for the restriction on <b>key</b> and <b>val</b>.</p>
<p>If <b>key</b> is a managing key, <b>val</b> must be a managed object. In this case, the reference count of the old value, if not NULL, is decremented by one, and that of <b>val</b> is incremented by one.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mplist_put()</b> returns a sublist of <b>plist</b> whose first element is the just modified or added one. Otherwise, it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
