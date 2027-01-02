---
title: "ZyanStringView_(3)"
name: "zyanstringview_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanstringview_/"
description: "ZyanStringView_"
---

<p>ZyanStringView_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;String.h&gt;</code></pre><h3>Public Attributes</h3><p>ZyanString string</p><h2>Detailed Description</h2>
<p>Defines the <b>ZyanStringView</b><b> struct.</b></p>

<p>The <b>ZyanStringView</b><b> type provides a view inside a string (</b><b>ZyanString</b><b> instances, null- terminated C-style strings, or even not-null-terminated custom strings). A view is immutable by design and can't be directly converted to a C-style string.</b></p>

<p>Views might become invalid (e.g. pointing to invalid memory), if the underlying string gets destroyed or resized.</p>

<p>The <b>ZYAN_STRING_TO_VIEW</b><b> macro can be used to cast a </b><b>ZyanString</b><b> to a </b><b>ZyanStringView</b><b> pointer without any runtime overhead. Casting a view to a normal string is not supported and will lead to unexpected behavior (use </b><b>ZyanStringDuplicate</b><b> to create a deep-copy instead).</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h2>Member Data Documentation</h2> <h3><b>ZyanString</b> ZyanStringView_::string</h3>
<p>The string data.</p>

<p>The view internally re-uses the normal string struct to allow casts without any runtime overhead.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
