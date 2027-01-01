---
title: "minput_get_title_icon(3)"
name: "minput_get_title_icon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_get_title_icon/"
description: "minput_get_title_icon –"
---

<p>minput_get_title_icon –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* minput_get_title_icon (MSymbol language, MSymbol name)</code></pre><h2>DESCRIPTION</h2>
<p>Get title and icon filename of an input method. The <b>minput_get_title_icon()</b> function returns a plist containing a title and icon filename (if any) of an input method specified by <b>language</b> and <b>name</b>.</p>
<p>The first element of the plist has key <b>Mtext</b> and the value is an M-text of the title for identifying the input method. The second element (if any) has key <b>Mtext</b> and the value is an M-text of the icon image (absolute) filename for the same purpose.</p> <h2>RETURN VALUE</h2>
<p>If there exists a specified input method and it defines an title, a plist is returned. Otherwise, NULL is returned. The caller must free the plist by <b>m17n_object_unref()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
