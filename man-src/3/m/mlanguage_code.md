---
title: "mlanguage_code(3)"
name: "mlanguage_code"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlanguage_code/"
description: "mlanguage_code –"
---

<p>mlanguage_code –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mlanguage_code (MSymbol language, int len)</code></pre><h2>DESCRIPTION</h2>
<p>Get a language code. The <b>mlanguage_code()</b> function returns a symbol whose name is the ISO639 language code of <b>language</b>. <b>language</b> is a symbol whose name is an ISO639-2 3-letter language code, an ISO639-1 2-letter language codes, or an English word.</p>
<p><b>len</b> specifies the type of the returned language code. If it is 3, an ISO639-2 3-letter language code is returned. If it is 2, an ISO639-1 2-letter language code is returned when defined; otherwise <b>Mnil</b> is returned. If it is 0, a 2-letter code is returned when defined; otherwise a 3-letter code is returned.</p> <h2>RETURN VALUE</h2>
<p>If the information is available, this function returns a non-<b>Mnil</b> symbol. Otherwise, it returns <b>Mnil</b>.</p> <h2>SEE ALSO</h2>
<p><b>mlanguage_name_list()</b>, <b>mlanguage_text()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
