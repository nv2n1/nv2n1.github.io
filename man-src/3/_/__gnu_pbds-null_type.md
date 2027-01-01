---
title: "__gnu_pbds::null_type(3)"
name: "__gnu_pbds-null_type"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-null_type/"
description: "__gnu_pbds::null_type – Represents no type, or absence of type, for template tricks."
---

<p>__gnu_pbds::null_type – Represents no type, or absence of type, for template tricks.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tag_and_trait.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::null_node_update&lt; node_const_iterator, node_iterator, Cmp_Fn, _Alloc &gt; *, __gnu_pbds::null_node_update&lt; node_const_iterator, node_iterator, _ATraits, _Alloc &gt; *, __gnu_pbds::null_node_update&lt; node_const_iterator, node_const_iterator, _ATraits, _Alloc &gt; *, __gnu_pbds::null_node_update&lt; __it_type, __it_type, Cmp_Fn, _Alloc &gt;, and __gnu_pbds::null_node_update&lt; _Tp1, _Tp2, _Tp3, _Tp4 &gt;.</p><h2>Detailed Description</h2>
<p>Represents no type, or absence of type, for template tricks.</p>
<p>In a mapped-policy, indicates that an associative container is a set.</p>

<p>In a list-update policy, indicates that each link does not need metadata.</p>

<p>In a hash policy, indicates that the combining hash function is actually a ranged hash function.</p>

<p>In a probe policy, indicates that the combining probe function is actually a ranged probe function.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
