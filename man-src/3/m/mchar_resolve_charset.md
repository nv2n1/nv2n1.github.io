---
title: "mchar_resolve_charset(3)"
name: "mchar_resolve_charset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_resolve_charset/"
description: "mchar_resolve_charset –"
---

<p>mchar_resolve_charset –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mchar_resolve_charset (MSymbol symbol)</code></pre><h2>DESCRIPTION</h2>
<p>Resolve charset name. The <b>mchar_resolve_charset()</b> function returns <b>symbol</b> if it represents a charset. Otherwise, canonicalize <b>symbol</b> as to a charset name, and if the canonicalized name represents a charset, return it. Otherwise, return <b>Mnil</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
