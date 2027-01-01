---
title: "mchartable_set(3)"
name: "mchartable_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchartable_set/"
description: "mchartable_set –"
---

<p>mchartable_set –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mchartable_set (MCharTable * table, int c, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Assign a value to a character in a chartable. The <b>mchartable_set()</b> function sets the value of character <b>c</b> in chartable <b>table</b> to <b>val</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mchartable_set()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_CHAR</p> <h2>SEE ALSO</h2>
<p><b>mchartable_lookup()</b>, <b>mchartable_set_range()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
