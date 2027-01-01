---
title: "mchar_put_prop(3)"
name: "mchar_put_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_put_prop/"
description: "mchar_put_prop –"
---

<p>mchar_put_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mchar_put_prop (int c, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Set the value of a character property. The <b>mchar_put_prop()</b> function searches character <b>c</b> for the character property whose key is <b>key</b> and assigns <b>val</b> to the value of the found property.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mchar_put_prop()</b> returns 0. Otherwise, it returns -1.
</p> <h2>ERRORS</h2>
<p>MERROR_SYMBOL, MERROR_DB</p> <h2>SEE ALSO</h2>
<p><b>mchar_define_property()</b>, <b>mchar_get_prop()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
