---
title: "std::aligned_union(3)"
name: "std-aligned_union"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-aligned_union/"
description: "std::aligned_union< _Len, _Types > – Provide aligned storage for types."
---

<p>std::aligned_union&lt; _Len, _Types &gt; – Provide aligned storage for types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><h3>Public Types</h3><pre><code>typedef aligned_storage&lt; _S_len, alignment_value &gt;::type type
The storage.</code></pre><h3>Static Public Attributes</h3><p>static const size_t alignment_value The value of the strictest alignment of _Types.</p><h2>Detailed Description</h2> <h3>template&lt;size_t _Len, typename... _Types&gt;</h3>
<p>struct std::aligned_union&lt; _Len, _Types &gt;&quot;Provide aligned storage for types.</p>
<p>[meta.trans.other]</p>

<p>Provides aligned storage for any of the provided types of at least size _Len.</p>

<p><b>See also</b></p>
<p>aligned_storage</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;size_t _Len, typename... _Types&gt; typedef <b>aligned_storage</b>&lt;_S_len,<b>alignment_value</b>&gt;::type <b>std::aligned_union</b>&lt; _Len, _Types &gt;::type</h3>
<p>The storage.</p> <h2>Member Data Documentation</h2> <h3>template&lt;size_t _Len, typename... _Types&gt; const size_t <b>std::aligned_union</b>&lt; _Len, _Types &gt;::alignment_value [static]</h3>
<p>The value of the strictest alignment of _Types.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
