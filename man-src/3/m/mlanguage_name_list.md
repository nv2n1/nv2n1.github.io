---
title: "mlanguage_name_list(3)"
name: "mlanguage_name_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlanguage_name_list/"
description: "mlanguage_name_list –"
---

<p>mlanguage_name_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mlanguage_name_list (MSymbol language, MSymbol target, MSymbol script, MSymbol territory)</code></pre><h2>DESCRIPTION</h2>
<p>Return the language names written in the specified language. The <b>mlanguage_name_list()</b> function returns a plist of LANGUAGE's names written in TARGET language. SCRIPT and TERRITORY, if not <b>Mnil</b>, specifies which script and territory to concern at first.</p>
<p>LANGUAGE and TARGET must be a symbol whose name is an ISO639-2 3-letter language code or an ISO639-1 2-letter language codes. TARGET may be <b>Mnil</b>, in which case, the language of the current locale is used. If locale is not set or is C, English is used.</p>
<p>SCRIPT and TERRITORY must be a symbol whose name is a script and territory name of a locale (e.g. 'TW', 'SG') respectively.</p> <h2>RETURN VALUE</h2>
<p>If the translation is available, this function returns a non-empty plist. The first element has key <b>MText</b> and the value is an M-text of a translated language name. If the succeeding elements also have key <b>MText</b>, their values are M-texts of alternate translations.</p>
<p>If no translation is available, NULL is returned.</p>
<p>The returned plist should not be modified nor freed.</p> <h2>SEE ALSO</h2>
<p><b>mlanguage_code()</b>, <b>mlanguage_text()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
