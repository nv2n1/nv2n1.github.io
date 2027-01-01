---
title: "mtext_put_prop(3)"
name: "mtext_put_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_put_prop/"
description: "mtext_put_prop –"
---

<p>mtext_put_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_put_prop (MText * mt, int from, int to, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Set a text property.
The mtext_put_prop() function sets a text property to the
characters between @b from (inclusive) and @b to (exclusive) in M-text
@b mt.  @b key and @b val specify the key and the value of the text
property.  With this function,
</pre>

<pre>                     FROM                   TO
M-text: |&lt;------------|-------- MT ---------|------------&gt;|
PROP  :  &lt;------------------ OLD_VAL --------------------&gt;
</pre><p>becomes</p>

<pre>                     FROM                   TO
M-text: |&lt;------------|-------- MT ---------|------------&gt;|
PROP  :  &lt;-- OLD_VAL-&gt;&lt;-------- VAL -------&gt;&lt;-- OLD_VAL--&gt;</pre>

<pre>@par Return value:
If the operation was successful, mtext_put_prop() returns 0.
Otherwise it returns -1 and assigns an error code to the external
variable #merror_code.   
@par Errors:
@c MERROR_RANGE, @c MERROR_SYMBOL
@par See Also:
mtext_put_prop_values(), mtext_get_prop(),
mtext_get_prop_values(), mtext_push_prop(),
mtext_pop_prop(), mtext_prop_range()   
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
