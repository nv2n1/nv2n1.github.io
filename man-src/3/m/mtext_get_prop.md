---
title: "mtext_get_prop(3)"
name: "mtext_get_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_get_prop/"
description: "mtext_get_prop –"
---

<p>mtext_get_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mtext_get_prop (MText * mt, int pos, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get the value of the topmost text property. The <b>mtext_get_prop()</b> function searches the character at <b>pos</b> in M-text <b>mt</b> for the text property whose key is <b>key</b>.</p> <h2>RETURN VALUE</h2>
<p>If a text property is found, <b>mtext_get_prop()</b> returns the value of the property. If the property has multiple values, it returns the topmost one. If no such property is found, it returns NULL without changing the external variable <b>merror_code</b>.</p>
<p>If an error is detected, <b>mtext_get_prop()</b> returns NULL and assigns an error code to the external variable <b>merror_code</b>.</p>
<p><b>Note</b></p>

<p>If NULL is returned without an error, there are two possibilities:</p>

<dl> 
<dt>•</dt> 
<dd>the character at <b>pos</b> does not have a property whose key is <b>key</b>, or</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>the character does have such a property and its value is NULL.  </dd>
</dl>
<p>If you need to distinguish these two cases, use the <b>mtext_get_prop_values()</b> function instead. <br/>
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE, MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>mtext_get_prop_values()</b>, <b>mtext_put_prop()</b>, <b>mtext_put_prop_values()</b>, <b>mtext_push_prop()</b>, <b>mtext_pop_prop()</b>, <b>mtext_prop_range()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
