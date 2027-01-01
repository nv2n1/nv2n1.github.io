---
title: "minput_get_description(3)"
name: "minput_get_description"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_get_description/"
description: "minput_get_description –"
---

<p>minput_get_description –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* minput_get_description (MSymbol language, MSymbol name)</code></pre><h2>DESCRIPTION</h2>
<p>Get description text of an input method. The <b>minput_get_description()</b> function returns an M-text that describes the input method specified by <b>language</b> and <b>name</b>.</p> <h2>RETURN VALUE</h2>
<p>If the specified input method has a description text, a pointer to <b>MText</b> is returned. The caller has to free it by <b>m17n_object_unref()</b>. If the input method does not have a description text, NULL is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
