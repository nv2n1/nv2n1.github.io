---
title: "mplist_push(3)"
name: "mplist_push"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_push/"
description: "mplist_push –"
---

<p>mplist_push –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_push (MPlist * plist, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Add a property at the beginning of a property list. The <b>mplist_push()</b> function inserts at the beginning of property list <b>plist</b> a property whose key is <b>key</b> and value is <b>val</b>.</p>
<p>If <b>key</b> is a managing key, <b>val</b> must be a managed object. In this case, the reference count of <b>val</b> is incremented by one.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, this function returns <b>plist</b>. Otherwise, it returns NULL<b>.</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
