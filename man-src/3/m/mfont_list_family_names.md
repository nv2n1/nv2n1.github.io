---
title: "mfont_list_family_names(3)"
name: "mfont_list_family_names"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_list_family_names/"
description: "mfont_list_family_names –"
---

<p>mfont_list_family_names –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mfont_list_family_names (MFrame * frame)</code></pre><h2>DESCRIPTION</h2>
<p>Get a list of font famiy names. The <b>mfont_list_family_names()</b> functions returns a list of font family names available on frame <b>frame</b>.</p> <h2>RETURN VALUE</h2>  <p>This function returns a plist whose keys are <b>Msymbol</b> and values are symbols representing font family names. The elements are sorted by alphabetical order. The plist must be freed by <b>m17n_object_unref()</b>. If not font is found, it returns NULL.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
