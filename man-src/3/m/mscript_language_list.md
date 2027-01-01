---
title: "mscript_language_list(3)"
name: "mscript_language_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mscript_language_list/"
description: "mscript_language_list –"
---

<p>mscript_language_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mscript_language_list (MSymbol script)</code></pre><h2>DESCRIPTION</h2>
<p>List languages that use a specified script. The <b>mscript_language_list()</b> function lists languages that use <b>script</b>. <b>script</b> is a symbol whose name is the lower-cased version of a script name that appears in the Unicode Character Database.</p> <h2>RETURN VALUE</h2>  <p>This function returns a well-formed plist whose keys are <b>Msymbol</b> and values are symbols whose names are ISO639-1 2-letter codes (or ISO639-2 3-letter codes, if the former is not available). The caller should not modify nor free it. If the m17n library does not know about <b>script</b>, it returns @ c NULL.</p> <h2>SEE ALSO</h2>
<p><b>mscript_list()</b>, <b>mlanguage_list()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
