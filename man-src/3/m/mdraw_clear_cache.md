---
title: "mdraw_clear_cache(3)"
name: "mdraw_clear_cache"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_clear_cache/"
description: "mdraw_clear_cache –"
---

<p>mdraw_clear_cache –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void mdraw_clear_cache (MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>clear cached information. <br/> The <b>mdraw_clear_cache()</b> function clear cached information on M-text <b>mt</b> that was attached by any of the drawing functions. When the behavior of `format' or `line_break' member functions of <b>MDrawControl</b> is changed, the cache must be cleared.</p> <h2>SEE ALSO</h2>
<p><b>MDrawControl</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
