---
title: "std::function.h(3)"
name: "std-function-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-function-h/"
description: "std_function.h"
---

<p>std_function.h</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>struct std::__is_location_invariant&lt; _Tp &gt; class std::_Function_base Base class of all polymorphic function object wrappers. class std::bad_function_call Exception class thrown when class template function's operator() is called with an empty target. class std::function&lt; _Res(_ArgTypes...)&gt; Polymorphic function wrapper.</p><h3>Namespaces</h3><p>namespace std ISO C++ entities toplevel namespace is std. namespace std::__detail Implementation details not part of the namespace std interface.</p><h3>Enumerations</h3><p>enum _Manager_operation { __get_type_info, __get_functor_ptr, __clone_functor, __destroy_functor }</p><h3>Functions</h3><p>template&lt;typename _Res, typename... _Args&gt; bool std::operator!= (const function&lt; _Res(_Args...)&gt; &amp;__f, nullptr_t) noexcept Compares a polymorphic function object wrapper against 0 (the NULL pointer). template&lt;typename _Res, typename... _Args&gt; bool std::operator!= (nullptr_t, const function&lt; _Res(_Args...)&gt; &amp;__f) noexcept This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. template&lt;typename _Res, typename... _Args&gt; bool std::operator== (const function&lt; _Res(_Args...)&gt; &amp;__f, nullptr_t) noexcept Compares a polymorphic function object wrapper against 0 (the NULL pointer). template&lt;typename _Res, typename... _Args&gt; bool std::operator== (nullptr_t, const function&lt; _Res(_Args...)&gt; &amp;__f) noexcept This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. template&lt;typename _Res, typename... _Args&gt; void std::swap (function&lt; _Res(_Args...)&gt; &amp;__x, function&lt; _Res(_Args...)&gt; &amp;__y) noexcept Swap the targets of two polymorphic function object wrappers.</p><h2>Detailed Description</h2>
<p>This is an internal header file, included by other library headers. Do not attempt to use it directly. Instead, include &lt;functional&gt;.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
