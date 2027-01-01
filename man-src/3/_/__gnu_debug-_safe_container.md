---
title: "__gnu_debug::_Safe_container(3)"
name: "__gnu_debug-_safe_container"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_container/"
description: "__gnu_debug::_Safe_container< _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware > – Safe class dealing with some allocator dependent operations."
---

<p>__gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt; – Safe class dealing with some allocator dependent operations.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;safe_container.h&gt;</code></pre><p>Inherited by __gnu_debug::basic_string&lt; char &gt;, __gnu_debug::basic_string&lt; wchar_t &gt;, __gnu_debug::basic_string&lt; char16_t &gt;, __gnu_debug::basic_string&lt; char32_t &gt;, std::__debug::forward_list&lt; _Tp, _Alloc &gt;, std::__debug::iterator&lt; _Tp, _Alloc &gt;, std::__debug::iterator&lt; _Tp, _Alloc &gt;, __gnu_debug::basic_string&lt; _CharT, _Traits, _Allocator &gt;, std::__debug::deque&lt; _Tp, _Allocator &gt;, std::__debug::forward_list&lt; _Tp, _Alloc &gt;, std::__debug::list&lt; _Tp, _Allocator &gt;, std::__debug::map&lt; _Key, _Tp, _Compare, _Allocator &gt;, std::__debug::multimap&lt; _Key, _Tp, _Compare, _Allocator &gt;, std::__debug::multiset&lt; _Key, _Compare, _Allocator &gt;, std::__debug::set&lt; _Key, _Compare, _Allocator &gt;, std::__debug::unordered_map&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;, std::__debug::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;, std::__debug::unordered_multiset&lt; _Value, _Hash, _Pred, _Alloc &gt;, std::__debug::unordered_set&lt; _Value, _Hash, _Pred, _Alloc &gt;, and std::__debug::vector&lt; _Tp, _Allocator &gt;.</p><h3>Public Member Functions</h3><p>void _M_swap (_Safe_container &amp;__x) noexcept _Safe_container &amp; operator= (_Safe_container &amp;&amp;__x) noexcept _Safe_container &amp; operator= (const _Safe_container &amp;) noexcept</p><h3>Protected Member Functions</h3><p>_Safe_container (_Safe_container &amp;&amp;)=default _Safe_container (_Safe_container &amp;&amp;__x, const _Alloc &amp;__a) _Safe_container (const _Safe_container &amp;)=default _Safe_container &amp; _M_safe () noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _SafeContainer, typename _Alloc, template&lt; typename &gt; class _SafeBase, bool _IsCxx11AllocatorAware = true&gt;</h3>
<p>class __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;&quot;Safe class dealing with some allocator dependent operations.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
