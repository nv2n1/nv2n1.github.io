---
title: "mdebug_hook(3)"
name: "mdebug_hook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdebug_hook/"
description: "mdebug_hook –"
---

<p>mdebug_hook –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdebug_hook (void)</code></pre><h2>DESCRIPTION</h2>
<p>Hook function called on an error. The <b>mdebug_hook()</b> function is called when an error happens. It returns -1 without doing anything. It is useful to set a break point on this function in a debugger.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
