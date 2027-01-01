---
title: "mdatabase_find(3)"
name: "mdatabase_find"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdatabase_find/"
description: "mdatabase_find –"
---

<p>mdatabase_find –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MDatabase* mdatabase_find (MSymbol tag0, MSymbol tag1, MSymbol tag2, MSymbol tag3)</code></pre><h2>DESCRIPTION</h2>
<p>Look for a data in the database. The <b>mdatabase_find()</b> function searches the m17n database for a data who has tags <b>tag0</b> through <b>tag3</b>, and returns a pointer to the data. If such a data is not found, it returns NULL.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
