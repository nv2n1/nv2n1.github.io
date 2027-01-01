---
title: "m17n_object_unref(3)"
name: "m17n_object_unref"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17n_object_unref/"
description: "m17n_object_unref –"
---

<p>m17n_object_unref –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int m17n_object_unref (void * object)</code></pre><h2>DESCRIPTION</h2>
<p>Decrement the reference count of a managed object. The <b>m17n_object_unref()</b> function decrements the reference count of the managed object pointed to by <b>object</b>. When the reference count becomes zero, the object is freed by its freer function.</p> <h2>RETURN VALUE</h2>
<p>This function returns the resulting reference count if it fits in a 16-bit unsigned integer (i.e. less than 0x10000). Otherwise, it returns -1. Thus, the return value zero means that <b>object</b> is freed.</p> <h2>ERRORS</h2>
<p>This function never fails.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
