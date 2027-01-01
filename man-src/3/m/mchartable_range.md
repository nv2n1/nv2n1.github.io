---
title: "mchartable_range(3)"
name: "mchartable_range"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchartable_range/"
description: "mchartable_range –"
---

<p>mchartable_range –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void mchartable_range (MCharTable * table, int * from, int * to)</code></pre><h2>DESCRIPTION</h2>
<p>Search for characters that have non-default value. The <b>mchartable_range()</b> function searches chartable <b>table</b> for the first and the last character codes that do not have the default value of <b>table</b>, and set <b>from</b> and <b>to</b> to them, respectively. If all characters have the default value, both <b>from</b> and <b>to</b> are set to -1.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
