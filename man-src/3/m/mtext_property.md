---
title: "mtext_property(3)"
name: "mtext_property"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_property/"
description: "mtext_property –"
---

<p>mtext_property –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MTextProperty* mtext_property (MSymbol key, void * val, int control_bits)</code></pre><h2>DESCRIPTION</h2>
<p>Create a text property. The <b>mtext_property()</b> function returns a newly allocated text property whose key is <b>key</b> and value is <b>val</b>. The created text property is not attached to any M-text, i.e. it is detached.</p>
<p><b>control_bits</b> must be 0 or logical OR of enum MTextPropertyControl.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
