---
title: "waffle_attrib_list_get_with_default(3)"
name: "waffle_attrib_list_get_with_default"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_attrib_list_get_with_default/"
description: "waffle_attrib_list, waffle_attrib_list_length, waffle_attrib_list_get, waffle_attrib_list_get_with_default, waffle_attrib_list_update – Utilities for attribute lists"
---

<p>waffle_attrib_list, waffle_attrib_list_length, waffle_attrib_list_get, waffle_attrib_list_get_with_default, waffle_attrib_list_update – Utilities for attribute lists</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
DEPRECATED bool waffle_attrib_list_length(const int32_t attrib_list[]);
DEPRECATED bool waffle_attrib_list_get(const int32_t attrib_list[], int32_t key, int32_t *value);
DEPRECATED bool waffle_attrib_list_get_with_default(const int32_t attrib_list[], int32_t key, int32_t *value, int32_t default_value);
DEPRECATED bool waffle_attrib_list_update(int32_t attrib_list[], int32_t key, int32_t *value);</code></pre><h3>Deprecation</h3><p>All functions above are deprecated in Waffle 1.6 and later.</p><h2>DESCRIPTION</h2>
<p>An attribute list is a zero-terminated list of <b>int32_t</b> key/value pairs or a null pointer. A null pointer is interpreted as an empty list, whose only member is the terminal zero. For concrete examples of attribute lists, see the &quot;Examples&quot; section in <b><a href="/docs/linux/man/3-waffle_config/">waffle_config</a></b>(3).</p>
<p>All attribute list functions can be called before waffle has been successfully initialized with <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3).</p>
<p><b>waffle_attrib_list_length()</b></p>
<p>Return the number of key/value pairs in the list.</p>
<p><b>waffle_attrib_list_get()</b></p>
<p>Get the <i>value</i> associated with <i>key</i>. If the list does not contain the <i>key</i>, then <i>value</i> is not dereferenced. Return true if and only if the list contains the <i>key</i>.</p>
<p><b>waffle_attrib_list_get_with_default()</b></p>
<p>Equivalent to <b>waffle_attrib_list_get()</b> except that if the list does not contain the <i>key</i> then <i>value</i> is set to a <i>default_value</i>.</p>
<p><b>waffle_attrib_list_update()</b></p>
<p>Update the <i>value</i> associated with <i>key</i>. If the list does not contain the <i>key</i> then the list is not modified. Return true if and only if the list contains the <i>key</i>.</p> <h2>ERRORS</h2>
<p>All attribute list functions set the error code to <b>WAFFLE_NO_ERROR</b> and can be called before waffle has been successfully initialized with <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3).</p>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
