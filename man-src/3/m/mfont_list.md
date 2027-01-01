---
title: "mfont_list(3)"
name: "mfont_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_list/"
description: "mfont_list –"
---

<p>mfont_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mfont_list (MFrame * frame, MFont * font, MSymbol language, int maxnum)</code></pre><h2>DESCRIPTION</h2>
<p>Get a list of fonts. The <b>mfont_list()</b> functions returns a list of fonts available on frame <b>frame</b>. <b>font</b>, if not NULL, limits fonts to ones that match with <b>font</b>. <b>language</b>, if not Mnil, limits fonts to ones that support <b>language</b>. <b>maxnum</b>, if greater than 0, limits the number of fonts.</p>
<p><b>language</b> argument exists just for backward compatibility, and the use is deprecated. Use <b>Mlanguage</b> font property instead. If <b>font</b> already has <b>Mlanguage</b> property, <b>language</b> is ignored.</p> <h2>RETURN VALUE</h2>
<p>This function returns a plist whose keys are family names and values are pointers to the object <b>MFont</b>. The plist must be freed by <b>m17n_object_unref()</b>. If no font is found, it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
