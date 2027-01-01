---
title: "std::aligned_storage(3)"
name: "std-aligned_storage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-aligned_storage/"
description: "std::aligned_storage< _Len, _Align > – Alignment type."
---

<p>std::aligned_storage&lt; _Len, _Align &gt; – Alignment type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><h2>Detailed Description</h2> <h3>template&lt;std::size_t _Len, std::size_t _Align = __alignof__(typename __aligned_storage_msa&lt;_Len&gt;::__type)&gt;</h3>
<p>struct std::aligned_storage&lt; _Len, _Align &gt;&quot;Alignment type.</p>
<p>The value of _Align is a default-alignment which shall be the most stringent alignment requirement for any C++ object type whose size is no greater than _Len (3.9). The member typedef type shall be a POD type suitable for use as uninitialized storage for any object whose size is at most _Len and whose alignment is a divisor of _Align.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
