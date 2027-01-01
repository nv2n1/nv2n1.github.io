---
title: "m17n_object_ref(3)"
name: "m17n_object_ref"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17n_object_ref/"
description: "m17n_object_ref –"
---

<p>m17n_object_ref –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int m17n_object_ref (void * object)</code></pre><h2>DESCRIPTION</h2>
<p>Increment the reference count of a managed object. The <b>m17n_object_ref()</b> function increments the reference count of the managed object pointed to by <b>object</b>.</p> <h2>RETURN VALUE</h2>
<p>This function returns the resulting reference count if it fits in a 16-bit unsigned integer (i.e. less than 0x10000). Otherwise, it return -1.</p> <h2>ERRORS</h2>
<p>This function never fails.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
