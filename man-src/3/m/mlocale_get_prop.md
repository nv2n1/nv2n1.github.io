---
title: "mlocale_get_prop(3)"
name: "mlocale_get_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlocale_get_prop/"
description: "mlocale_get_prop –"
---

<p>mlocale_get_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mlocale_get_prop (MLocale * locale, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get the value of a locale property. The <b>mlocale_get_prop()</b> function returns the value of a property <b>key</b> of local <b>locale</b>. <b>key</b> must be <b>Mname</b>, <b>Mlanguage</b>, <b>Mterritory</b>, <b>Mcodeset</b>, <b>Mmodifier</b>, or <b>Mcoding</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
