---
title: "__gnu_pbds::point_invalidation_guarantee(3)"
name: "__gnu_pbds-point_invalidation_guarantee"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-point_invalidation_guarantee/"
description: "__gnu_pbds::point_invalidation_guarantee"
---

<p>__gnu_pbds::point_invalidation_guarantee</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tag_and_trait.hpp&gt;</code></pre><p>Inherits __gnu_pbds::basic_invalidation_guarantee.</p><p>Inherited by __gnu_pbds::range_invalidation_guarantee.</p><h2>Detailed Description</h2>
<p>Signifies an invalidation guarantee that includes all those of its base, and additionally, that any point-type iterator, pointer, or reference to a container object's mapped value type is valid as long as its corresponding entry has not be erased, regardless of modifications to the container object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
