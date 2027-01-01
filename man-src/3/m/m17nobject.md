---
title: "m17nObject(3)"
name: "m17nobject"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nobject/"
description: "m17nObject_-_Managed_Ob – – Objects managed by the reference count"
---

<p>m17nObject_-_Managed_Ob – - Objects managed by the reference count</p>

 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct M17NObjectHead The first member of a managed object.</p><h3>Functions</h3><p>void * m17n_object (int size, void(*freer)(void *)) int m17n_object_ref (void *object) Increment the reference count of a managed object. int m17n_object_unref (void *object) Decrement the reference count of a managed object.</p><h2>Detailed Description</h2>
<p>Objects managed by the reference count</p>

<p>Managed objects are objects managed by the reference count.</p>
<p>There are some types of m17n objects that are managed by their reference count. Those objects are called <i>managed</i> <i>objects</i>. When created, the reference count of a managed object is initialized to one. The <b>m17n_object_ref()</b> function increments the reference count of a managed object by one, and the <b>m17n_object_unref()</b> function decrements by one. A managed object is automatically freed when its reference count becomes zero.</p>
<p>A property whose key is a managing key can have only a managed object as its value. Some functions, for instance <b>msymbol_put()</b> and <b>mplist_put()</b>, pay special attention to such a property.</p>
<p>In addition to the predefined managed object types, users can define their own managed object types. See the documentation of the <b>m17n_object()</b> for more details.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>Data Structure Documentation</h2> <h3>M17NObjectHead</h3>
<p>The first member of a managed object.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>void* M17NObjectHead::filler[2]</b> Hidden from applications.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
