---
title: "mlocale_set(3)"
name: "mlocale_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlocale_set/"
description: "mlocale_set –"
---

<p>mlocale_set –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MLocale* mlocale_set (int category, const char * name)</code></pre><h2>DESCRIPTION</h2>
<p>Set the current locale. The <b>mlocale_set()</b> function sets or query a part of the current locale. The part is specified by <b>category</b> which must be a valid first argument to setlocale().</p>
<p>If <b>locale</b> is not NULL, the locale of the specified part is set to <b>locale</b>. If <b>locale</b> is not supported by the system, the current locale is not changed.</p>
<p>If <b>locale</b> is NULL, the current locale of the specified part is queried.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful, <b>mlocale_set()</b> returns an opaque locale object that corresponds to the locale. The name of the locale can be acquired by the function <b>mlocale_get_prop()</b>. Otherwise, it returns NULL.
</p> <h2>ERRORS</h2>
<p>MERROR_LOCALE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
