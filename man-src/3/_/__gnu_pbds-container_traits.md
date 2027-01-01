---
title: "__gnu_pbds::container_traits(3)"
name: "__gnu_pbds-container_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-container_traits/"
description: "__gnu_pbds::container_traits< Cntnr > – Container traits."
---

<p>__gnu_pbds::container_traits&lt; Cntnr &gt; – Container traits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tag_and_trait.hpp&gt;</code></pre><p>Inherits __gnu_pbds::container_traits_base&lt; Cntnr::container_category &gt;.</p><h3>Public Types</h3><pre><code>enum { order_preserving, erase_can_throw, split_join_can_throw, reverse_iteration }
typedef container_traits_base&lt; container_category &gt; base_type
typedef Cntnr::container_category container_category
typedef Cntnr container_type
typedef base_type::invalidation_guarantee invalidation_guarantee</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Cntnr&gt;</h3>
<p>struct __gnu_pbds::container_traits&lt; Cntnr &gt;&quot;Container traits.</p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;typename Cntnr&gt; anonymous enum</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>order_preserving </i></b></dt> 
<dd>True only if Cntnr objects guarantee storing keys by order.</dd> 
<dt><b><i>erase_can_throw </i></b></dt> 
<dd>True only if erasing a key can throw.</dd> 
<dt><b><i>split_join_can_throw </i></b></dt> 
<dd>True only if split or join operations can throw.</dd> 
<dt><b><i>reverse_iteration </i></b></dt> 
<dd>True only reverse iterators are supported.  </dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
