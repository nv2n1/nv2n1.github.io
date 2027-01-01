---
title: "mplist_put_func(3)"
name: "mplist_put_func"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mplist_put_func/"
description: "mplist_put_func –"
---

<p>mplist_put_func –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mplist_put_func (MPlist * plist, MSymbol key, M17NFunc func)</code></pre><h2>DESCRIPTION</h2>
<p>Set the value (function pointer) of a property in a property list. The <b>mplist_put_func()</b> function is similar to <b>mplist_put()</b> but for setting function pointer <b>func</b> in property list <b>plist</b> for key <b>key</b>. <b>key</b> must not be a managing key.</p> <h2>SEE ALSO</h2>
<p><b>mplist_put()</b>, <b>M17N_FUNC()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
