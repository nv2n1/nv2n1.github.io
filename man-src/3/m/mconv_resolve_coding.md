---
title: "mconv_resolve_coding(3)"
name: "mconv_resolve_coding"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_resolve_coding/"
description: "mconv_resolve_coding –"
---

<p>mconv_resolve_coding –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mconv_resolve_coding (MSymbol symbol)</code></pre><h2>DESCRIPTION</h2>
<p>Resolve coding system name. The <b>mconv_resolve_coding()</b> function returns <b>symbol</b> if it represents a coding system. Otherwise, canonicalize <b>symbol</b> as to a coding system name, and if the canonicalized name represents a coding system, return it. Otherwise, return <b>Mnil</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
