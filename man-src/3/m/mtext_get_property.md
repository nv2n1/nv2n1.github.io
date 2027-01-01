---
title: "mtext_get_property(3)"
name: "mtext_get_property"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_get_property/"
description: "mtext_get_property –"
---

<p>mtext_get_property –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MTextProperty* mtext_get_property (MText * mt, int pos, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get the topmost text property. The <b>mtext_get_property()</b> function searches the character at position <b>pos</b> in M-text <b>mt</b> for a text property whose key is <b>key</b>.</p> <h2>RETURN VALUE</h2>
<p>If a text property is found, <b>mtext_get_property()</b> returns it. If there are multiple text properties, it returns the topmost one. If no such property is found, it returns NULL without changing the external variable <b>merror_code</b>.</p>
<p>If an error is detected, <b>mtext_get_property()</b> returns NULL and assigns an error code to the external variable <b>merror_code</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
