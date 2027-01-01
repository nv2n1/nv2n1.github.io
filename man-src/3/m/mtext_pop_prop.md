---
title: "mtext_pop_prop(3)"
name: "mtext_pop_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_pop_prop/"
description: "mtext_pop_prop –"
---

<p>mtext_pop_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_pop_prop (MText * mt, int from, int to, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Pop a text property.
The mtext_pop_prop() function removes the topmost text property
whose key is @b key from the characters between @b from (inclusive)
and and @b to (exclusive) in @b mt.
This function does nothing if characters in the region have no
such text property. With this function,
</pre>

<pre>                    FROM                    TO
M-text: |&lt;------------|-------- MT ---------|------------&gt;|
PROP  :  &lt;------------------ OLD_VAL --------------------&gt;
</pre>

<pre>becomes
</pre>

<pre>                    FROM                    TO
M-text: |&lt;------------|-------- MT ---------|------------&gt;|
PROP  :  &lt;--OLD_VAL--&gt;|                     |&lt;--OLD_VAL--&gt;|
</pre>

<pre>@par Return value:
If the operation was successful, mtext_pop_prop() return 0.
Otherwise it returns -1 and assigns an error code to the external
variable #merror_code.   
@par Errors:
@c MERROR_RANGE, @c MERROR_SYMBOL
@par See Also:
mtext_put_prop(), mtext_put_prop_values(),
mtext_get_prop(), mtext_get_prop_values(),
mtext_push_prop(), mtext_prop_range()   
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
