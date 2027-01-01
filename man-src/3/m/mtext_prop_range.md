---
title: "mtext_prop_range(3)"
name: "mtext_prop_range"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_prop_range/"
description: "mtext_prop_range –"
---

<p>mtext_prop_range –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_prop_range (MText * mt, MSymbol key, int pos, int * from, int * to, int deeper)</code></pre><h2>DESCRIPTION</h2>
<p>Find the range where the value of a text property is the same. The <b>mtext_prop_range()</b> function investigates the extent where all characters have the same value for a text property. It first finds the value of the property specified by <b>key</b> of the character at <b>pos</b> in M-text <b>mt</b>. Then it checks if adjacent characters have the same value for the property <b>key</b>. The beginning and the end of the found range are stored to the variable pointed to by <b>from</b> and <b>to</b>. The character position stored in <b>from</b> is inclusive but that in <b>to</b> is exclusive; this fashion is compatible with the range specification in the <b>mtext_put_prop()</b> function, etc.</p>
<p>If <b>deeper</b> is not 0, not only the topmost but also all the stacked properties whose key is <b>key</b> are compared.</p>
<p>If <b>from</b> is NULL, the beginning of range is not searched for. If <b>to</b> is NULL, the end of range is not searched for.</p> <h2>RETURN VALUE</h2>  <p>If the operation was successful, <b>mtext_prop_range()</b> returns the number of values the property <b>key</b> has at pos. Otherwise it returns -1 and assigns an error code to the external variable merror_code. <br/>
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE, MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>mtext_put_prop()</b>, <b>mtext_put_prop_values()</b>, <b>mtext_get_prop()</b>, <b>mtext_get_prop_values()</b>, <b>mtext_pop_prop()</b>, <b>mtext_push_prop()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
