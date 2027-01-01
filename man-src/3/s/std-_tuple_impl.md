---
title: "std::_Tuple_impl(3)"
name: "std-_tuple_impl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_tuple_impl/"
description: "std::_Tuple_impl< _Idx, _Elements >"
---

<p>std::_Tuple_impl&lt; _Idx, _Elements &gt;</p>  <h2>Detailed Description</h2> <h3>template&lt;size_t _Idx, typename... _Elements&gt;</h3>
<p>struct std::_Tuple_impl&lt; _Idx, _Elements &gt;&quot;Contains the actual implementation of the tuple template, stored as a recursive inheritance hierarchy from the first element (most derived class) to the last (least derived class). The Idx parameter gives the 0-based index of the element stored at this point in the hierarchy; we use it to implement a constant-time get() operation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
