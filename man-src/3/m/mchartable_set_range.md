---
title: "mchartable_set_range(3)"
name: "mchartable_set_range"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchartable_set_range/"
description: "mchartable_set_range –"
---

<p>mchartable_set_range –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mchartable_set_range (MCharTable * table, int from, int to, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Assign a value to the characters in the specified range. The <b>mchartable_set_range()</b> function assigns value <b>val</b> to the characters from <b>from</b> to <b>to</b> (both inclusive) in chartable <b>table</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mchartable_set_range()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>. If <b>from</b> is greater than <b>to</b>, <b>mchartable_set_range()</b> returns immediately without an error.
</p> <h2>ERRORS</h2>
<p>MERROR_CHAR</p> <h2>SEE ALSO</h2>
<p><b>mchartable_set()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
