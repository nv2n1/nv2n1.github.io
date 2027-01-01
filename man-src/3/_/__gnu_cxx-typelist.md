---
title: "__gnu_cxx::typelist(3)"
name: "__gnu_cxx-typelist"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-typelist/"
description: "__gnu_cxx::typelist – GNU typelist extensions for public compile-time use."
---

<p>__gnu_cxx::typelist – GNU typelist extensions for public compile-time use.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>template&lt;typename Fn, typename Typelist&gt; void apply (Fn &amp;, Typelist)
template&lt;typename Fn, typename Typelist&gt; void apply_generator (Fn &amp;fn, Typelist)
template&lt;typename Fn, typename TypelistT, typename TypelistV&gt; void apply_generator (Fn &amp;fn, TypelistT, TypelistV)
template&lt;typename Gn, typename Typelist&gt; void apply_generator (Gn &amp;, Typelist)
Apply all typelist types to generator functor. template&lt;typename Gn, typename TypelistT, typename TypelistV&gt; void apply_generator (Gn &amp;, TypelistT, TypelistV)</code></pre><h2>Detailed Description</h2>
<p>GNU typelist extensions for public compile-time use.</p> <h2>Function Documentation</h2> <h3>template&lt;typename Gn, typename Typelist&gt; void __gnu_cxx::typelist::apply_generator (Gn &amp; , Typelist )</h3>
<p>Apply all typelist types to generator functor.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
