---
title: "mdatabase_list(3)"
name: "mdatabase_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdatabase_list/"
description: "mdatabase_list –"
---

<p>mdatabase_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mdatabase_list (MSymbol tag0, MSymbol tag1, MSymbol tag2, MSymbol tag3)</code></pre><h2>DESCRIPTION</h2>
<p>Return a data list of the m17n database. The <b>mdatabase_list()</b> function searches the m17n database for data who have tags <b>tag0</b> through <b>tag3</b>, and returns their list by a plist. The value <b>Mnil</b> in <b>tagn</b> means a wild card that matches any tag. Each element of the plist has key <b>Mt</b> and value a pointer to type <b>MDatabase</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
