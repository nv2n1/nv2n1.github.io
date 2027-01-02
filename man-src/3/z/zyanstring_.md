---
title: "ZyanString_(3)"
name: "zyanstring_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanstring_/"
description: "ZyanString_"
---

<p>ZyanString_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;String.h&gt;</code></pre><h3>Public Attributes</h3><p>ZyanStringFlags flags ZyanVector vector</p><h2>Detailed Description</h2>
<p>Defines the <b>ZyanString</b><b> struct.</b></p>

<p>The <b>ZyanString</b><b> type is implemented as a size-prefixed string - which allows for a lot of performance optimizations. Nevertheless null-termination is guaranteed at all times to provide maximum compatibility with default C-style strings (use </b><b>ZyanStringGetData</b><b> to access the C-style string).</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h2>Member Data Documentation</h2> <h3><b>ZyanStringFlags</b> ZyanString_::flags</h3>
<p>String flags.</p> <h3><b>ZyanVector</b> ZyanString_::vector</h3>
<p>The vector that contains the actual string.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
