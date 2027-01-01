---
title: "mplist_get(3)"
name: "mplist_get"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_get/"
description: "mplist_get –"
---

<p>mplist_get –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mplist_get (MPlist * plist, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get the value of a property in a property list. The <b>mplist_get()</b> function searches property list <b>plist</b> from the beginning for a property whose key is <b>key</b>. If such a property is found, its value is returned as the type of (void *)<b>. If not found,</b> <b>NULL</b> is returned.</p>
<p>When NULL is returned, there are two possibilities: one is the case where no property is found (see above); the other is the case where a property is found and its value is NULL. In case that these two cases must be distinguished, use the <b>mplist_find_by_key()</b> function. <br/>
</p> <h2>SEE ALSO</h2>
<p><b>mplist_find_by_key()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
