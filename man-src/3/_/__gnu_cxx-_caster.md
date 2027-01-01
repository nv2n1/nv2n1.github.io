---
title: "__gnu_cxx::_Caster(3)"
name: "__gnu_cxx-_caster"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-_caster/"
description: "__gnu_cxx::_Caster< _ToType >"
---

<p>__gnu_cxx::_Caster&lt; _ToType &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cast.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _ToType::element_type * type</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _ToType&gt;</h3>
<p>struct __gnu_cxx::_Caster&lt; _ToType &gt;&quot;These functions are here to allow containers to support non standard pointer types. For normal pointers, these resolve to the use of the standard cast operation. For other types the functions will perform the appropriate cast to/from the custom pointer class so long as that class meets the following conditions: 1) has a typedef element_type which names tehe type it points to. 2) has a get() const method which returns element_type*. 3) has a constructor which can take one element_type* argument. This type supports the semantics of the pointer cast operators (below.)</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
