---
title: "__gnu_debug::basic_string(3)"
name: "__gnu_debug-basic_string"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-basic_string/"
description: "__gnu_debug::basic_string< _CharT, _Traits, _Allocator > – Class std::basic_string with safety/checking/debug instrumentation."
---

<p>__gnu_debug::basic_string&lt; _CharT, _Traits, _Allocator &gt; – Class std::basic_string with safety/checking/debug instrumentation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string&gt;</code></pre><p>Inherits __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;, and std::basic_string&lt; _CharT, _Traits, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Allocator allocator_type
typedef __gnu_debug::_Safe_iterator&lt; typename _Base::const_iterator, basic_string &gt; const_iterator
typedef _Base::const_pointer const_pointer
typedef _Base::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef _Base::difference_type difference_type
typedef __gnu_debug::_Safe_iterator&lt; typename _Base::iterator, basic_string &gt; iterator
typedef _Base::pointer pointer
typedef _Base::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef _Base::size_type size_type
typedef _Traits traits_type
typedef _Traits::char_type value_type</code></pre><h3>Public Member Functions</h3><p>basic_string (_Base &amp;&amp;__base) noexcept template&lt;typename _InputIterator&gt; basic_string (_InputIterator __begin, _InputIterator __end, const _Allocator &amp;__a=_Allocator()) basic_string (basic_string &amp;&amp;)=default basic_string (basic_string &amp;&amp;__s, const _Allocator &amp;__a) noexcept(std::is_nothrow_constructible&lt; _Base, _Base, const _Allocator &amp; &gt;::value) basic_string (const _Allocator &amp;__a) noexcept basic_string (const _Base &amp;__base) basic_string (const _CharT *__s, const _Allocator &amp;__a=_Allocator()) basic_string (const _CharT *__s, size_type __n, const _Allocator &amp;__a=_Allocator()) basic_string (const basic_string &amp;)=default basic_string (const basic_string &amp;__s, const _Allocator &amp;__a) basic_string (const basic_string &amp;__str, size_type __pos, size_type __n=_Base::npos, const _Allocator &amp;__a=_Allocator()) basic_string (size_type __n, _CharT __c, const _Allocator &amp;__a=_Allocator()) basic_string (std::initializer_list&lt; _CharT &gt; __l, const _Allocator &amp;__a=_Allocator()) const _Base &amp; _M_base () const noexcept _Base &amp; _M_base () noexcept template&lt;typename _InputIterator&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; _M_replace_dispatch (iterator __i1, iterator __i2, _InputIterator __k1, _InputIterator __k2, __false_type) void _M_swap (_Safe_container &amp;__x) noexcept template&lt;typename _InIterator&gt; _CharT * _S_construct (_InIterator __beg, _InIterator __end, const _Alloc &amp;__a, forward_iterator_tag) template&lt;typename _InputIterator&gt; basic_string &amp; append (_InputIterator __first, _InputIterator __last) basic_string &amp; append (const _CharT *__s) basic_string &amp; append (const _CharT *__s, size_type __n) basic_string &amp; append (const basic_string &amp;__str) basic_string &amp; append (const basic_string &amp;__str, size_type __pos, size_type __n) basic_string &amp; append (size_type __n, _CharT __c) template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; append (const _Tp &amp;__svt) Append a string_view. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; append (const _Tp &amp;__svt, size_type __pos, size_type __n=npos) Append a range of characters from a string_view. basic_string &amp; append (const basic_string &amp;__str) Append a string to this string. basic_string &amp; append (const basic_string &amp;__str, size_type __pos, size_type __n=npos) Append a substring. basic_string &amp; append (initializer_list&lt; _CharT &gt; __l) Append an initializer_list of characters. template&lt;typename _InputIterator&gt; basic_string &amp; assign (_InputIterator __first, _InputIterator __last) basic_string &amp; assign (basic_string &amp;&amp;__x) noexcept(noexcept(std::declval&lt; _Base &amp; &gt;().assign(std::move(__x)))) basic_string &amp; assign (const _CharT *__s) basic_string &amp; assign (const _CharT *__s, size_type __n) basic_string &amp; assign (const basic_string &amp;__str, size_type __pos, size_type __n) basic_string &amp; assign (const basic_string &amp;__x) basic_string &amp; assign (size_type __n, _CharT __c) basic_string &amp; assign (std::initializer_list&lt; _CharT &gt; __l) basic_string &amp; assign (basic_string &amp;&amp;__str) noexcept(allocator_traits&lt; _Alloc &gt;::is_always_equal::value) Set value to contents of another string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; assign (const _Tp &amp;__svt) Set value from a string_view. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; assign (const _Tp &amp;__svt, size_type __pos, size_type __n=npos) Set value from a range of characters in a string_view. basic_string &amp; assign (const basic_string &amp;__str) Set value to contents of another string. basic_string &amp; assign (const basic_string &amp;__str, size_type __pos, size_type __n=npos) Set value to a substring of a string. reference at (size_type __n) Provides access to the data contained in the string. const_reference at (size_type __n) const Provides access to the data contained in the string. reference back () const_reference back () const noexcept iterator begin () const_iterator begin () const noexcept const _CharT * c_str () const noexcept size_type capacity () const noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () int compare (const _CharT *__s) const int compare (const basic_string &amp;__str) const int compare (size_type __pos1, size_type __n1, const _CharT *__s) const int compare (size_type __pos1, size_type __n1, const _CharT *__s, size_type __n2) const int compare (size_type __pos1, size_type __n1, const basic_string &amp;__str) const int compare (size_type __pos1, size_type __n1, const basic_string &amp;__str, size_type __pos2, size_type __n2) const template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; compare (const _Tp &amp;__svt) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Compare to a string_view. int compare (const basic_string &amp;__str) const Compare to a string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; compare (size_type __pos, size_type __n, const _Tp &amp;__svt) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Compare to a string_view. int compare (size_type __pos, size_type __n, const basic_string &amp;__str) const Compare substring to a string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; compare (size_type __pos1, size_type __n1, const _Tp &amp;__svt, size_type __pos2, size_type __n2=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Compare to a string_view. int compare (size_type __pos1, size_type __n1, const basic_string &amp;__str, size_type __pos2, size_type __n2=npos) const Compare substring to a substring. size_type copy (_CharT *__s, size_type __n, size_type __pos=0) const const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept const _CharT * data () const noexcept _CharT * data () noexcept Return non-const pointer to contents. bool empty () const noexcept iterator end () const_iterator end () const noexcept iterator erase (__const_iterator __first, __const_iterator __last) iterator erase (__const_iterator __position) basic_string &amp; erase (size_type __pos=0, size_type __n=_Base::npos) iterator erase (iterator __first, iterator __last) Remove a range of characters. iterator erase (iterator __position) Remove one character. size_type find (_CharT __c, size_type __pos=0) const noexcept size_type find (const _CharT *__s, size_type __pos, size_type __n) const size_type find (const _CharT *__s, size_type __pos=0) const size_type find (const basic_string &amp;__str, size_type __pos=0) const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find (const _Tp &amp;__svt, size_type __pos=0) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find position of a string_view. size_type find (const basic_string &amp;__str, size_type __pos=0) const noexcept Find position of a string. size_type find_first_not_of (_CharT __c, size_type __pos=0) const noexcept size_type find_first_not_of (const _CharT *__s, size_type __pos, size_type __n) const size_type find_first_not_of (const _CharT *__s, size_type __pos=0) const size_type find_first_not_of (const basic_string &amp;__str, size_type __pos=0) const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_first_not_of (const _Tp &amp;__svt, size_type __pos=0) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find position of a character not in a string_view. size_type find_first_not_of (const basic_string &amp;__str, size_type __pos=0) const noexcept Find position of a character not in string. size_type find_first_of (_CharT __c, size_type __pos=0) const noexcept size_type find_first_of (const _CharT *__s, size_type __pos, size_type __n) const size_type find_first_of (const _CharT *__s, size_type __pos=0) const size_type find_first_of (const basic_string &amp;__str, size_type __pos=0) const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_first_of (const _Tp &amp;__svt, size_type __pos=0) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find position of a character of a string_view. size_type find_first_of (const basic_string &amp;__str, size_type __pos=0) const noexcept Find position of a character of string. size_type find_last_not_of (_CharT __c, size_type __pos=_Base::npos) const noexcept size_type find_last_not_of (const _CharT *__s, size_type __pos, size_type __n) const size_type find_last_not_of (const _CharT *__s, size_type __pos=_Base::npos) const size_type find_last_not_of (const basic_string &amp;__str, size_type __pos=_Base::npos) const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_last_not_of (const _Tp &amp;__svt, size_type __pos=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find last position of a character not in a string_view. size_type find_last_not_of (const basic_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a character not in string. size_type find_last_of (_CharT __c, size_type __pos=_Base::npos) const noexcept size_type find_last_of (const _CharT *__s, size_type __pos, size_type __n) const size_type find_last_of (const _CharT *__s, size_type __pos=_Base::npos) const size_type find_last_of (const basic_string &amp;__str, size_type __pos=_Base::npos) const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_last_of (const _Tp &amp;__svt, size_type __pos=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find last position of a character of string. size_type find_last_of (const basic_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a character of string. reference front () const_reference front () const noexcept allocator_type get_allocator () const noexcept Return copy of allocator used to construct this string. iterator insert (__const_iterator __p, _CharT __c) template&lt;typename _InputIterator&gt; iterator insert (__const_iterator __p, _InputIterator __first, _InputIterator __last) iterator insert (const_iterator __p, size_type __n, _CharT __c) iterator insert (const_iterator __p, std::initializer_list&lt; _CharT &gt; __l) basic_string &amp; insert (size_type __pos, const _CharT *__s) basic_string &amp; insert (size_type __pos, const _CharT *__s, size_type __n) basic_string &amp; insert (size_type __pos, size_type __n, _CharT __c) basic_string &amp; insert (size_type __pos1, const basic_string &amp;__str) basic_string &amp; insert (size_type __pos1, const basic_string &amp;__str, size_type __pos2, size_type __n) iterator insert (iterator __p, _CharT __c) Insert one character. template&lt;class _InputIterator&gt; void insert (iterator __p, _InputIterator __beg, _InputIterator __end) Insert a range of characters. void insert (iterator __p, initializer_list&lt; _CharT &gt; __l) Insert an initializer_list of characters. void insert (iterator __p, size_type __n, _CharT __c) Insert multiple characters. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; insert (size_type __pos, const _Tp &amp;__svt) Insert a string_view. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; insert (size_type __pos1, const _Tp &amp;__svt, size_type __pos2, size_type __n=npos) Insert a string_view. basic_string &amp; insert (size_type __pos1, const basic_string &amp;__str) Insert value of a string. basic_string &amp; insert (size_type __pos1, const basic_string &amp;__str, size_type __pos2, size_type __n=npos) Insert a substring. size_type length () const noexcept Returns the number of characters in the string, not including any null-termination. size_type max_size () const noexcept Returns the size() of the largest possible string. operator __sv_type () const noexcept Convert to a string_view. basic_string &amp; operator+= (_CharT __c) basic_string &amp; operator+= (const _CharT *__s) basic_string &amp; operator+= (const basic_string &amp;__str) basic_string &amp; operator+= (std::initializer_list&lt; _CharT &gt; __l) template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; operator+= (const _Tp &amp;__svt) Append a string_view. basic_string &amp; operator+= (const basic_string &amp;__str) Append a string to this string. basic_string &amp; operator= (_CharT __c) basic_string &amp; operator= (basic_string &amp;&amp;)=default basic_string &amp; operator= (const _CharT *__s) basic_string &amp; operator= (const basic_string &amp;)=default basic_string &amp; operator= (std::initializer_list&lt; _CharT &gt; __l) reference operator[] (size_type __pos) const_reference operator[] (size_type __pos) const noexcept void pop_back () void push_back (_CharT __c) reverse_iterator rbegin () const_reverse_iterator rbegin () const noexcept reverse_iterator rend () const_reverse_iterator rend () const noexcept template&lt;typename _InputIterator&gt; basic_string &amp; replace (__const_iterator __i1, __const_iterator __i2, _InputIterator __j1, _InputIterator __j2) basic_string &amp; replace (__const_iterator __i1, __const_iterator __i2, const _CharT *__s) basic_string &amp; replace (__const_iterator __i1, __const_iterator __i2, const _CharT *__s, size_type __n) basic_string &amp; replace (__const_iterator __i1, __const_iterator __i2, const basic_string &amp;__str) basic_string &amp; replace (__const_iterator __i1, __const_iterator __i2, size_type __n, _CharT __c) basic_string &amp; replace (__const_iterator __i1, __const_iterator __i2, std::initializer_list&lt; _CharT &gt; __l) basic_string &amp; replace (size_type __pos, size_type __n1, const _CharT *__s) basic_string &amp; replace (size_type __pos, size_type __n1, const _CharT *__s, size_type __n2) basic_string &amp; replace (size_type __pos, size_type __n1, size_type __n2, _CharT __c) basic_string &amp; replace (size_type __pos1, size_type __n1, const basic_string &amp;__str) basic_string &amp; replace (size_type __pos1, size_type __n1, const basic_string &amp;__str, size_type __pos2, size_type __n2) template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; replace (const_iterator __i1, const_iterator __i2, const _Tp &amp;__svt) Replace range of characters with string_view. basic_string &amp; replace (iterator __i1, iterator __i2, _CharT *__k1, _CharT *__k2) template&lt;class _InputIterator&gt; basic_string &amp; replace (iterator __i1, iterator __i2, _InputIterator __k1, _InputIterator __k2) Replace range of characters with range. basic_string &amp; replace (iterator __i1, iterator __i2, const _CharT *__k1, const _CharT *__k2) basic_string &amp; replace (iterator __i1, iterator __i2, const _CharT *__s) Replace range of characters with C string. basic_string &amp; replace (iterator __i1, iterator __i2, const _CharT *__s, size_type __n) Replace range of characters with C substring. basic_string &amp; replace (iterator __i1, iterator __i2, const basic_string &amp;__str) Replace range of characters with string. basic_string &amp; replace (iterator __i1, iterator __i2, const_iterator __k1, const_iterator __k2) basic_string &amp; replace (iterator __i1, iterator __i2, initializer_list&lt; _CharT &gt; __l) Replace range of characters with initializer_list. basic_string &amp; replace (iterator __i1, iterator __i2, iterator __k1, iterator __k2) basic_string &amp; replace (iterator __i1, iterator __i2, size_type __n, _CharT __c) Replace range of characters with multiple characters. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; replace (size_type __pos, size_type __n, const _Tp &amp;__svt) Replace range of characters with string_view. basic_string &amp; replace (size_type __pos, size_type __n, const basic_string &amp;__str) Replace characters with value from another string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; replace (size_type __pos1, size_type __n1, const _Tp &amp;__svt, size_type __pos2, size_type __n2=npos) Replace range of characters with string_view. basic_string &amp; replace (size_type __pos1, size_type __n1, const basic_string &amp;__str, size_type __pos2, size_type __n2=npos) Replace characters with value from another string. void reserve () Equivalent to shrink_to_fit(). void reserve (size_type __res_arg) Attempt to preallocate enough memory for specified number of characters. void resize (size_type __n) void resize (size_type __n, _CharT __c) size_type rfind (_CharT __c, size_type __pos=_Base::npos) const noexcept size_type rfind (const _CharT *__s, size_type __pos, size_type __n) const size_type rfind (const _CharT *__s, size_type __pos=_Base::npos) const size_type rfind (const basic_string &amp;__str, size_type __pos=_Base::npos) const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; rfind (const _Tp &amp;__svt, size_type __pos=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find last position of a string_view. size_type rfind (const basic_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a string. void shrink_to_fit () noexcept size_type size () const noexcept Returns the number of characters in the string, not including any null-termination. basic_string substr (size_type __pos=0, size_type __n=_Base::npos) const void swap (basic_string &amp;__x) noexcept(/*conditional */) void swap (basic_string &amp;__s) noexcept(/*conditional */) Swap contents with another string.</p><h3>Static Public Attributes</h3><p>static const size_type npos Value returned by various member functions when they fail.</p><h3>Protected Member Functions</h3><p>_Safe_container &amp; _M_safe () noexcept</p><h3>Friends</h3><p>template&lt;typename _ItT, typename _SeqT, typename _CatT&gt; class ::__gnu_debug::_Safe_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt;</h3>
<p>class __gnu_debug::basic_string&lt; _CharT, _Traits, _Allocator &gt;&quot;Class std::basic_string with safety/checking/debug instrumentation.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const _Tp &amp; __svt) [inline], [inherited]</h3>
<p>Append a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to be appended.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const _Tp &amp; __svt, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Append a range of characters from a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to be appended from.
<br/>
<i>__pos</i> The position in the string_view to append from.
<br/>
<i>__n</i> The number of characters to append from the string_view.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inherited]</h3>
<p>Append a string to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>References <b>capacity()</b>, <b>reserve()</b>, <b>size()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::collate&lt; _CharT &gt;::do_transform()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::operator&gt;&gt;()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inherited]<b></b></h3>
<p>Append a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.
<br/>
<i>__pos</i> Index of the first character of str to append.
<br/>
<i>__n</i> The number of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> if <i>__pos</i> is not a valid index.</p>
<p>This function appends <i>__n</i> characters from <i>__str</i> starting at <i>__pos</i> to this string. If <i>__n</i> is is larger than the number of available characters in <i>__str</i>, the remainder of <i>__str</i> is appended.</p>
<p>References <b>capacity()</b>, <b>reserve()</b>, and <b>std::size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (<b>initializer_list</b>&lt; _CharT &gt; __l) [inline], [inherited]</h3>
<p>Append an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;&amp; __str) [inline], [noexcept], [inherited]</h3>
<p>Set value to contents of another string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets this string to the exact contents of <i>__str</i>. <i>__str</i> is a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const _Tp &amp; __svt) [inline], [inherited]</h3>
<p>Set value from a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The source object convertible to string_view.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const _Tp &amp; __svt, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Set value from a range of characters in a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The source object convertible to string_view.
<br/>
<i>__pos</i> The position in the string_view to assign from.
<br/>
<i>__n</i> The number of characters to assign.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inherited]</h3>
<p>Set value to contents of another string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>References <b>get_allocator()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; char &gt;::str()</b>, and <b>std::basic_stringbuf&lt; char &gt;::str()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Set value to a substring of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to use.
<br/>
<i>__pos</i> Index of the first character of str.
<br/>
<i>__n</i> Number of characters to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> if <i>pos</i> is not a valid index.</p>
<p>This function sets this string to the substring of <i>__str</i> consisting of <i>__n</i> characters at <i>__pos</i>. If <i>__n</i> is is larger than the number of available characters in <i>__str</i>, the remainder of <i>__str</i> is used.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::at (size_type __n) [inline]</h3>
<p>Provides access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read/write reference to the character.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the string. The function throws out_of_range if the check fails. Success results in unsharing the string.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::at (size_type __n) const [inline]</h3>
<p>Provides access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read-only (const) reference to the character.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the string. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::back () [inline]</h3>
<p>Returns a read/write reference to the data at the last element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::back () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::capacity () const [inline], [noexcept]</h3>
<p>Returns the total number of characters that the string can hold before needing to allocate more memory.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (const _Tp &amp; __svt) const [inline], [noexcept], [inherited]</h3>
<p>Compare to a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) const [inline], [inherited]</h3>
<p>Compare to a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Returns an integer &lt; 0 if this string is ordered before <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if this string is ordered after <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of size() and str.size(). The function then compares the two strings by calling traits::compare(data(), str.data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos, size_type __n, const _Tp &amp; __svt) const [inline], [noexcept], [inherited]</h3>
<p>Compare to a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> A position in the string to start comparing from.
<br/>
<i>__n</i> The number of characters to compare.
<br/>
<i>__svt</i> An object convertible to string_view to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos, size_type __n, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) const [inherited]</h3>
<p>Compare substring to a string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character of substring.
<br/>
<i>__n</i> Number of characters in substring.
<br/>
<i>__str</i> String to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n</i> characters starting at <i>__pos</i>. Returns an integer &lt; 0 if the substring is ordered before <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if the substring is ordered after <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of the length of the substring and <i>__str.size()</i>. The function then compares the two strings by calling traits::compare(substring.data(),str.data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>data()</b>, <b>std::min()</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos1, size_type __n1, const _Tp &amp; __svt, size_type __pos2, size_type __n2 = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Compare to a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> A position in the string to start comparing from.
<br/>
<i>__n1</i> The number of characters to compare.
<br/>
<i>__svt</i> An object convertible to string_view to compare against.
<br/>
<i>__pos2</i> A position in the string_view to start comparing from.
<br/>
<i>__n2</i> The number of characters to compare.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos1, size_type __n1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos2, size_type __n2 = <b>npos</b><b>) const</b> [inherited]<b></b></h3>
<p>Compare substring to a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Index of first character of substring.
<br/>
<i>__n1</i> Number of characters in substring.
<br/>
<i>__str</i> String to compare against.
<br/>
<i>__pos2</i> Index of first character of substring of str.
<br/>
<i>__n2</i> Number of characters in substring of str.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n1</i> characters starting at <i>__pos1</i>. Form the substring of <i>__str</i> from the <i>__n2</i> characters starting at <i>__pos2</i>. Returns an integer &lt; 0 if this substring is ordered before the substring of <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if this substring is ordered after the substring of <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of the lengths of the substrings. The function then compares the two strings by calling traits::compare(substring.data(),str.substr(pos2,n2).data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>data()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; _CharT * <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::data () [inline], [noexcept], [inherited]</h3>
<p>Return non-const pointer to contents. This is a pointer to the character sequence held by the string. Modifying the characters in the sequence is allowed.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; bool <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the string is empty. Equivalent to *this == &quot;&quot;.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::erase (iterator __first, iterator __last) [inherited]</h3>
<p>Remove a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to remove.
<br/>
<i>__last</i> Iterator referencing the end of the range.</p>
<p><b>Returns</b></p>
<p>Iterator referencing location of first after removal.</p>
<p>Removes the characters in the range [first,last) from this string. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::erase (iterator __position) [inline], [inherited]</h3>
<p>Remove one character.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator referencing the character to remove.</p>
<p><b>Returns</b></p>
<p>iterator referencing same location after removal.</p>
<p>Removes the character at <i>__position</i> from this string. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (const _Tp &amp; __svt, size_type __pos = 0) const [inline], [noexcept], [inherited]</h3>
<p>Find position of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept], [inherited]</h3>
<p>Find position of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for value of <i>__str</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (const _Tp &amp; __svt, size_type __pos = 0) const [inline], [noexcept], [inherited]</h3>
<p>Find position of a character not in a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept], [inherited]</h3>
<p>Find position of a character not in string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_not_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_not_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_not_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (const _Tp &amp; __svt, size_type __pos = 0) const [inline], [noexcept], [inherited]</h3>
<p>Find position of a character of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept], [inherited]</h3>
<p>Find position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the characters of <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (const _Tp &amp; __svt, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Find last position of a character not in a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Find last position of a character not in string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_not_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_not_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_not_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (const _Tp &amp; __svt, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Find last position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Find last position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the characters of <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::front () [inline]</h3>
<p>Returns a read/write reference to the data at the first element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::front () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; allocator_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Return copy of allocator used to construct this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, _CharT __c) [inline], [inherited]</h3>
<p>Insert one character.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing position in string to insert at.
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>Iterator referencing newly inserted char.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts character <i>__c</i> at position referenced by <i>__p</i>. If adding character causes the length to exceed max_size(), length_error is thrown. If <i>__p</i> is beyond end of string, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, _InputIterator __beg, _InputIterator __end) [inline], [inherited]</h3>
<p>Insert a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing location in string to insert at.
<br/>
<i>__beg</i> Start of range.
<br/>
<i>__end</i> End of range.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts characters in range [__beg,__end). If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, <b>initializer_list</b>&lt; _CharT &gt; __l) [inline], [inherited]</h3>
<p>Insert an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing location in string to insert at.
<br/>
<i>__l</i> The initializer_list of characters to insert.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, size_type __n, _CharT __c) [inline], [inherited]</h3>
<p>Insert multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing location in string to insert at.
<br/>
<i>__n</i> Number of characters to insert
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts <i>__n</i> copies of character <i>__c</i> starting at the position referenced by iterator <i>__p</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos, const _Tp &amp; __svt) [inline], [inherited]</h3>
<p>Insert a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Position in string to insert at.
<br/>
<i>__svt</i> The object convertible to string_view to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos1, const _Tp &amp; __svt, size_type __pos2, size_type __n = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Insert a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Position in string to insert at.
<br/>
<i>__svt</i> The object convertible to string_view to insert from.
<br/>
<i>__pos2</i> Position in string_view to insert from.
<br/>
<i>__n</i> The number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline], [inherited]</h3>
<p>Insert value of a string.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Position in string to insert at.
<br/>
<i>__str</i> The string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts value of <i>__str</i> starting at <i>__pos1</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos2, size_type __n = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Insert a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Position in string to insert at.
<br/>
<i>__str</i> The string to insert.
<br/>
<i>__pos2</i> Start of characters in str to insert.
<br/>
<i>__n</i> Number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>pos1</i> &gt; size() or <i>__pos2</i> &gt; <i>str.size()</i>.</p>
<p>Starting at <i>pos1</i>, insert <i>__n</i> character of <i>__str</i> beginning with <i>__pos2</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos1</i> is beyond the end of this string or <i>__pos2</i> is beyond the end of <i>__str</i>, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::length () const [inline], [noexcept]</h3>
<p>Returns the number of characters in the string, not including any null-termination.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the size() of the largest possible string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator __sv_type () const [inline], [noexcept], [inherited]</h3>
<p>Convert to a string_view.</p>
<p><b>Returns</b></p>
<p>A string_view.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (const _Tp &amp; __svt) [inline], [inherited]</h3>
<p>Append a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to be appended.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline], [inherited]</h3>
<p>Append a string to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (const_iterator __i1, const_iterator __i2, const _Tp &amp; __svt) [inline], [inherited]</h3>
<p>Replace range of characters with string_view.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> An iterator referencing the start position to replace at.
<br/>
<i>__i2</i> An iterator referencing the end position for the replace.
<br/>
<i>__svt</i> The object convertible to string_view to insert from.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, _InputIterator __k1, _InputIterator __k2) [inline], [inherited]</h3>
<p>Replace range of characters with range.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__k1</i> Iterator referencing start of range to insert.
<br/>
<i>__k2</i> Iterator referencing end of range to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, characters in the range [__k1,__k2) are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, const _CharT * __s) [inline], [inherited]</h3>
<p>Replace range of characters with C string.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__s</i> C string value to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, the characters of <i>__s</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, const _CharT * __s, size_type __n) [inline], [inherited]</h3>
<p>Replace range of characters with C substring.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__s</i> C string value to insert.
<br/>
<i>__n</i> Number of characters from s to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, the first <i>__n</i> characters of <i>__s</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline], [inherited]</h3>
<p>Replace range of characters with string.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__str</i> String value to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, the value of <i>__str</i> is inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, <b>initializer_list</b>&lt; _CharT &gt; __l) [inline], [inherited]</h3>
<p>Replace range of characters with initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__l</i> The initializer_list of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, characters in the range [__k1,__k2) are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, size_type __n, _CharT __c) [inline], [inherited]</h3>
<p>Replace range of characters with multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__n</i> Number of characters to insert.
<br/>
<i>__c</i> Character to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, <i>__n</i> copies of <i>__c</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n, const _Tp &amp; __svt) [inline], [inherited]</h3>
<p>Replace range of characters with string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The position to replace at.
<br/>
<i>__n</i> The number of characters to replace.
<br/>
<i>__svt</i> The object convertible to string_view to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline], [inherited]</h3>
<p>Replace characters with value from another string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n</i> Number of characters to be replaced.
<br/>
<i>__str</i> String to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is beyond the end of this string.
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__pos,__pos+__n) from this string. In place, the value of <i>__str</i> is inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of the result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos1, size_type __n1, const _Tp &amp; __svt, size_type __pos2, size_type __n2 = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Replace range of characters with string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> The position to replace at.
<br/>
<i>__n1</i> The number of characters to replace.
<br/>
<i>__svt</i> The object convertible to string_view to insert from.
<br/>
<i>__pos2</i> The position in the string_view to insert from.
<br/>
<i>__n2</i> The number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos1, size_type __n1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos2, size_type __n2 = <b>npos</b><b>)</b> [inline]<b>, </b> [inherited]<b></b></h3>
<p>Replace characters with value from another string.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__str</i> String to insert.
<br/>
<i>__pos2</i> Index of first character of str to use.
<br/>
<i>__n2</i> Number of characters from str to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos1</i> &gt; size() or <i>__pos2</i> &gt; __str.size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__pos1,__pos1 + n) from this string. In place, the value of <i>__str</i> is inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of the result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::reserve ()</h3>
<p>Equivalent to shrink_to_fit().</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::reserve (size_type __res_arg)</h3>
<p>Attempt to preallocate enough memory for specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__res_arg</i> Number of characters required.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If <i>__res_arg</i> exceeds max_size().</p>
<p>This function attempts to reserve enough memory for the string to hold the specified number of characters. If the number requested is more than max_size(), length_error is thrown.</p>

<p>The advantage of this function is that if optimal code is a necessity and the user can determine the string length that will be required, the user can reserve the memory in advance, and thus prevent a possible reallocation of memory and copying of string data.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (const _Tp &amp; __svt, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Find last position of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b>, </b> [inherited]<b></b></h3>
<p>Find last position of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for value of <i>__str</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rfind()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rfind()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rfind()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the number of characters in the string, not including any null-termination.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::swap (basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __s) [noexcept], [inherited]</h3>
<p>Swap contents with another string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String to swap with.</p>
<p>Exchanges the contents of this string with that of <i>__s</i> in constant time.</p>
<p>References <b>get_allocator()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Allocator = std::allocator&lt;_CharT&gt;&gt; const size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Allocator &gt;::npos [static]</h3>
<p>Value returned by various member functions when they fail.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
