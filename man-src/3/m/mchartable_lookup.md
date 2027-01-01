---
title: "mchartable_lookup(3)"
name: "mchartable_lookup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchartable_lookup/"
description: "mchartable_lookup –"
---

<p>mchartable_lookup –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mchartable_lookup (MCharTable * table, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Return the assigned value of a character in a chartable. The <b>mchartable_lookup()</b> function returns the value assigned to character <b>c</b> in chartable <b>table</b>. If no value has been set for <b>c</b> explicitly, the default value of <b>table</b> is returned. If <b>c</b> is not a valid character, <b>mchartable_lookup()</b> returns NULL and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>ERRORS</h2>
<p>MERROR_CHAR</p> <h2>SEE ALSO</h2>
<p><b>mchartable_set()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
