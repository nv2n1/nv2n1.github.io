---
title: "mlanguage_text(3)"
name: "mlanguage_text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlanguage_text/"
description: "mlanguage_text –"
---

<p>mlanguage_text –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mlanguage_text (MSymbol language)</code></pre><h2>DESCRIPTION</h2>
<p>Return the language name written in that language. The <b>mlanguage_text()</b> function returns, in the form of M-text, the language name of <b>language</b> written in <b>language</b>. If the representative characters of the language are known, the characters of the returned M-text has a text property whose key is <b>Mtext</b> and whose value is an M-text that contains the representative characters.</p> <h2>RETURN VALUE</h2>
<p>If the information is available, this function returns an M-text that should not be modified nor freed. Otherwise, it returns NULL.</p> <h2>SEE ALSO</h2>
<p><b>mlanguage_code()</b>, <b>mlanguage_name()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
