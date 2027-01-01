---
title: "mplist_add(3)"
name: "mplist_add"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_add/"
description: "mplist_add –"
---

<p>mplist_add –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_add (MPlist * plist, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Add a property at the end of a property list. The <b>mplist_add()</b> function appends at the end of property list <b>plist</b> a property whose key is <b>key</b> and value is <b>val</b>. <b>key</b> can be any symbol other than Mnil.</p>
<p>If <b>key</b> is a managing key, <b>val</b> must be a managed object. In this case, the reference count of <b>val</b> is incremented by one.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mplist_add()</b> returns a sublist of <b>plist</b> whose first element is the just added one. Otherwise, it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
