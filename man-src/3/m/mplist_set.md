---
title: "mplist_set(3)"
name: "mplist_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_set/"
description: "mplist_set –"
---

<p>mplist_set –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_set (MPlist * plist, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Set the first property in a property list. The <b>mplist_set()</b> function sets the key and the value of the first property in property list <b>plist</b> to <b>key</b> and <b>value</b>, respectively. See the documentation of <b>mplist_add()</b> for the restriction on <b>key</b> and <b>val</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mplist_set()</b> returns <b>plist</b>. Otherwise, it returns NULL<b>.</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
