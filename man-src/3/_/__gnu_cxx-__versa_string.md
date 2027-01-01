---
title: "__gnu_cxx::__versa_string(3)"
name: "__gnu_cxx-__versa_string"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__versa_string/"
description: "__gnu_cxx::__versa_string< _CharT, _Traits, _Alloc, _Base > – Template class __versa_string."
---

<p>__gnu_cxx::__versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt; – Template class __versa_string.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vstring.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef __gnu_cxx::__normal_iterator&lt; const_pointer, __versa_string &gt; const_iterator
typedef _CharT_alloc_traits::const_pointer const_pointer
typedef const value_type &amp; const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef _CharT_alloc_type::difference_type difference_type
typedef __gnu_cxx::__normal_iterator&lt; pointer, __versa_string &gt; iterator
typedef _CharT_alloc_traits::pointer pointer
typedef value_type &amp; reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef _CharT_alloc_type::size_type size_type
typedef _Traits traits_type
typedef _Traits::char_type value_type</code></pre><h3>Public Member Functions</h3><p>__versa_string (__versa_string &amp;&amp;__str) noexcept String move constructor. template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; __versa_string (_InputIterator __beg, _InputIterator __end, const _Alloc &amp;__a=_Alloc()) Construct string as copy of a range. __versa_string (const __versa_string &amp;__str) Construct string with copy of value of __str. __versa_string (const __versa_string &amp;__str, size_type __pos, size_type __n, const _Alloc &amp;__a) Construct string as copy of a substring. __versa_string (const __versa_string &amp;__str, size_type __pos, size_type __n=npos) Construct string as copy of a substring. __versa_string (const _Alloc &amp;__a=_Alloc()) noexcept Construct an empty string using allocator a. __versa_string (const _CharT *__s, const _Alloc &amp;__a=_Alloc()) Construct string as copy of a C string. __versa_string (const _CharT *__s, size_type __n, const _Alloc &amp;__a=_Alloc()) Construct string initialized by a character array. __versa_string (size_type __n, _CharT __c, const _Alloc &amp;__a=_Alloc()) Construct string as multiple characters. __versa_string (std::initializer_list&lt; _CharT &gt; __l, const _Alloc &amp;__a=_Alloc()) Construct string from an initializer list. ~__versa_string () noexcept Destroy the string instance. template&lt;typename _InputIterator&gt; __versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; _M_replace_dispatch (const_iterator __i1, const_iterator __i2, _InputIterator __k1, _InputIterator __k2, std::__false_type) template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; __versa_string &amp; append (_InputIterator __first, _InputIterator __last) Append a range of characters. __versa_string &amp; append (const __versa_string &amp;__str) Append a string to this string. __versa_string &amp; append (const __versa_string &amp;__str, size_type __pos, size_type __n) Append a substring. __versa_string &amp; append (const _CharT *__s) Append a C string. __versa_string &amp; append (const _CharT *__s, size_type __n) Append a C substring. __versa_string &amp; append (size_type __n, _CharT __c) Append multiple characters. __versa_string &amp; append (std::initializer_list&lt; _CharT &gt; __l) Append an initializer_list of characters. __versa_string &amp; assign (__versa_string &amp;&amp;__str) noexcept Set value to contents of another string. template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; __versa_string &amp; assign (_InputIterator __first, _InputIterator __last) Set value to a range of characters. __versa_string &amp; assign (const __versa_string &amp;__str) Set value to contents of another string. __versa_string &amp; assign (const __versa_string &amp;__str, size_type __pos, size_type __n) Set value to a substring of a string. __versa_string &amp; assign (const _CharT *__s) Set value to contents of a C string. __versa_string &amp; assign (const _CharT *__s, size_type __n) Set value to a C substring. __versa_string &amp; assign (size_type __n, _CharT __c) Set value to multiple characters. __versa_string &amp; assign (std::initializer_list&lt; _CharT &gt; __l) Set value to an initializer_list of characters. reference at (size_type __n) Provides access to the data contained in the string. const_reference at (size_type __n) const Provides access to the data contained in the string. const_reference back () const noexcept reference back () noexcept const_iterator begin () const noexcept iterator begin () noexcept const _CharT * c_str () const noexcept Return const pointer to null-terminated contents. size_type capacity () const noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept int compare (const __versa_string &amp;__str) const Compare to a string. int compare (const _CharT *__s) const Compare to a C string. int compare (size_type __pos, size_type __n, const __versa_string &amp;__str) const Compare substring to a string. int compare (size_type __pos, size_type __n1, const _CharT *__s) const Compare substring to a C string. int compare (size_type __pos, size_type __n1, const _CharT *__s, size_type __n2) const Compare substring against a character array. int compare (size_type __pos1, size_type __n1, const __versa_string &amp;__str, size_type __pos2, size_type __n2) const Compare substring to a substring. size_type copy (_CharT *__s, size_type __n, size_type __pos=0) const Copy substring into C string. const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept const _CharT * data () const noexcept Return const pointer to contents. bool empty () const noexcept const_iterator end () const noexcept iterator end () noexcept iterator erase (const_iterator __first, const_iterator __last) Remove a range of characters. iterator erase (const_iterator __position) Remove one character. __versa_string &amp; erase (size_type __pos=0, size_type __n=npos) Remove characters. size_type find (_CharT __c, size_type __pos=0) const noexcept Find position of a character. size_type find (const __versa_string &amp;__str, size_type __pos=0) const noexcept Find position of a string. size_type find (const _CharT *__s, size_type __pos, size_type __n) const Find position of a C substring. size_type find (const _CharT *__s, size_type __pos=0) const Find position of a C string. size_type find_first_not_of (_CharT __c, size_type __pos=0) const noexcept Find position of a different character. size_type find_first_not_of (const __versa_string &amp;__str, size_type __pos=0) const noexcept Find position of a character not in string. size_type find_first_not_of (const _CharT *__s, size_type __pos, size_type __n) const Find position of a character not in C substring. size_type find_first_not_of (const _CharT *__s, size_type __pos=0) const Find position of a character not in C string. size_type find_first_of (_CharT __c, size_type __pos=0) const noexcept Find position of a character. size_type find_first_of (const __versa_string &amp;__str, size_type __pos=0) const noexcept Find position of a character of string. size_type find_first_of (const _CharT *__s, size_type __pos, size_type __n) const Find position of a character of C substring. size_type find_first_of (const _CharT *__s, size_type __pos=0) const Find position of a character of C string. size_type find_last_not_of (_CharT __c, size_type __pos=npos) const noexcept Find last position of a different character. size_type find_last_not_of (const __versa_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a character not in string. size_type find_last_not_of (const _CharT *__s, size_type __pos, size_type __n) const Find last position of a character not in C substring. size_type find_last_not_of (const _CharT *__s, size_type __pos=npos) const Find last position of a character not in C string. size_type find_last_of (_CharT __c, size_type __pos=npos) const noexcept Find last position of a character. size_type find_last_of (const __versa_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a character of string. size_type find_last_of (const _CharT *__s, size_type __pos, size_type __n) const Find last position of a character of C substring. size_type find_last_of (const _CharT *__s, size_type __pos=npos) const Find last position of a character of C string. const_reference front () const noexcept reference front () noexcept allocator_type get_allocator () const noexcept Return copy of allocator used to construct this string. iterator insert (const_iterator __p, _CharT __c) Insert one character. template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __p, _InputIterator __beg, _InputIterator __end) Insert a range of characters. iterator insert (const_iterator __p, size_type __n, _CharT __c) Insert multiple characters. iterator insert (const_iterator __p, std::initializer_list&lt; _CharT &gt; __l) Insert an initializer_list of characters. __versa_string &amp; insert (size_type __pos, const _CharT *__s) Insert a C string. __versa_string &amp; insert (size_type __pos, const _CharT *__s, size_type __n) Insert a C substring. __versa_string &amp; insert (size_type __pos, size_type __n, _CharT __c) Insert multiple characters. __versa_string &amp; insert (size_type __pos1, const __versa_string &amp;__str) Insert value of a string. __versa_string &amp; insert (size_type __pos1, const __versa_string &amp;__str, size_type __pos2, size_type __n) Insert a substring. size_type length () const noexcept Returns the number of characters in the string, not including any null-termination. size_type max_size () const noexcept Returns the size() of the largest possible string. __versa_string &amp; operator+= (_CharT __c) Append a character. __versa_string &amp; operator+= (const __versa_string &amp;__str) Append a string to this string. __versa_string &amp; operator+= (const _CharT *__s) Append a C string. __versa_string &amp; operator+= (std::initializer_list&lt; _CharT &gt; __l) Append an initializer_list of characters. __versa_string &amp; operator= (__versa_string &amp;&amp;__str) noexcept String move assignment operator. __versa_string &amp; operator= (_CharT __c) Set value to string of length 1. __versa_string &amp; operator= (const __versa_string &amp;__str) Assign the value of str to this string. __versa_string &amp; operator= (const _CharT *__s) Copy contents of __s into this string. __versa_string &amp; operator= (std::initializer_list&lt; _CharT &gt; __l) Set value to string constructed from initializer list. const_reference operator[] (size_type __pos) const noexcept Subscript access to the data contained in the string. reference operator[] (size_type __pos) noexcept Subscript access to the data contained in the string. void pop_back () Remove the last character. void push_back (_CharT __c) Append a single character. const_reverse_iterator rbegin () const noexcept reverse_iterator rbegin () noexcept const_reverse_iterator rend () const noexcept reverse_iterator rend () noexcept __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, _CharT *__k1, _CharT *__k2) template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, _InputIterator __k1, _InputIterator __k2) Replace range of characters with range. __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, const __versa_string &amp;__str) Replace range of characters with string. __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, const _CharT *__k1, const _CharT *__k2) __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, const _CharT *__s) Replace range of characters with C string. __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, const _CharT *__s, size_type __n) Replace range of characters with C substring. __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, const_iterator __k1, const_iterator __k2) __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, iterator __k1, iterator __k2) __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, size_type __n, _CharT __c) Replace range of characters with multiple characters. __versa_string &amp; replace (const_iterator __i1, const_iterator __i2, std::initializer_list&lt; _CharT &gt; __l) Replace range of characters with initializer_list. __versa_string &amp; replace (size_type __pos, size_type __n, const __versa_string &amp;__str) Replace characters with value from another string. __versa_string &amp; replace (size_type __pos, size_type __n1, const _CharT *__s) Replace characters with value of a C string. __versa_string &amp; replace (size_type __pos, size_type __n1, const _CharT *__s, size_type __n2) Replace characters with value of a C substring. __versa_string &amp; replace (size_type __pos, size_type __n1, size_type __n2, _CharT __c) Replace characters with multiple characters. __versa_string &amp; replace (size_type __pos1, size_type __n1, const __versa_string &amp;__str, size_type __pos2, size_type __n2) Replace characters with value from another string. void reserve (size_type __res_arg=0) Attempt to preallocate enough memory for specified number of characters. void resize (size_type __n) Resizes the string to the specified number of characters. void resize (size_type __n, _CharT __c) Resizes the string to the specified number of characters. size_type rfind (_CharT __c, size_type __pos=npos) const noexcept Find last position of a character. size_type rfind (const __versa_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a string. size_type rfind (const _CharT *__s, size_type __pos, size_type __n) const Find last position of a C substring. size_type rfind (const _CharT *__s, size_type __pos=npos) const Find last position of a C string. void shrink_to_fit () noexcept A non-binding request to reduce capacity() to size(). size_type size () const noexcept Returns the number of characters in the string, not including any null-termination. __versa_string substr (size_type __pos=0, size_type __n=npos) const Get a substring. void swap (__versa_string &amp;__s) noexcept Swap contents with another string.</p><h3>Static Public Attributes</h3><p>static const size_type npos Value returned by various member functions when they fail.</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt;</h3>
<p>class __gnu_cxx::__versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt;&quot;Template class __versa_string.</p>
<p>Data structure managing sequences of characters and character-like objects.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (const _Alloc &amp; __a = _Alloc()) [inline], [explicit], [noexcept]</h3>
<p>Construct an empty string using allocator <i>a</i>.</p>
<p>Referenced by <b>compare()</b>, <b>compare()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::substr()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (const __versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
<p>Construct string with copy of value of <i>__str</i>.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (__versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp;&amp; __str) [inline], [noexcept]</h3>
<p>String move constructor.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p>
<p>The newly-constructed string contains the exact contents of <i>__str</i>. The contents of <i>__str</i> are a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (<b>std::initializer_list</b>&lt; _CharT &gt; __l, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string from an initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> std::initializer_list of characters.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (const __versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Construct string as copy of a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.
<br/>
<i>__pos</i> Index of first character to copy from.
<br/>
<i>__n</i> Number of characters to copy (default remainder).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (const __versa_string&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos, size_type __n, const _Alloc &amp; __a) [inline]</h3>
<p>Construct string as copy of a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.
<br/>
<i>__pos</i> Index of first character to copy from.
<br/>
<i>__n</i> Number of characters to copy.
<br/>
<i>__a</i> Allocator to use.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (const _CharT * __s, size_type __n, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string initialized by a character array.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Source character array.
<br/>
<i>__n</i> Number of characters to copy.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p>
<p>NB: <i>__s</i> must have at least <i>__n</i> characters, '\0' has no special meaning.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (const _CharT * __s, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string as copy of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Source C string.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (size_type __n, _CharT __c, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string as multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters.
<br/>
<i>__c</i> Character to use.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::__versa_string (_InputIterator __beg, _InputIterator __end, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string as copy of a range.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of range.
<br/>
<i>__end</i> End of range.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::~<b>__versa_string</b> () [inline], [noexcept]</h3>
<p>Destroy the string instance.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Append a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to append.
<br/>
<i>__last</i> Iterator marking the end of the range.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Appends characters in the range [first,last) to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
<p>Append a string to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::append()</b>, <b>std::getline()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator+=()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator+=()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator+=()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos, size_type __n) [inline]</h3>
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
<p><i>std::out_of_range</i> if <i>pos</i> is not a valid index.</p>
<p>This function appends <i>__n</i> characters from <i>__str</i> starting at <i>__pos</i> to this string. If <i>__n</i> is is larger than the number of available characters in <i>__str</i>, the remainder of <i>__str</i> is appended.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (const _CharT * __s) [inline]</h3>
<p>Append a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (const _CharT * __s, size_type __n) [inline]</h3>
<p>Append a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to append.
<br/>
<i>__n</i> The number of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (size_type __n, _CharT __c) [inline]</h3>
<p>Append multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of characters to append.
<br/>
<i>__c</i> The character to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Appends n copies of c to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::append (<b>std::initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Append an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (<b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp;&amp; __str) [inline], [noexcept]</h3>
<p>Set value to contents of another string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets this string to the exact contents of <i>__str</i>. <i>__str</i> is a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Set value to a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to append.
<br/>
<i>__last</i> Iterator marking the end of the range.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Sets value of string to characters in the range [first,last).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
<p>Set value to contents of another string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator=()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator=()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator=()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::operator=()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos, size_type __n) [inline]</h3>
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
<p><i>std::out_of_range</i> if <i>__pos</i> is not a valid index.</p>
<p>This function sets this string to the substring of <i>__str</i> consisting of <i>__n</i> characters at <i>__pos</i>. If <i>__n</i> is is larger than the number of available characters in <i>__str</i>, the remainder of <i>__str</i> is used.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (const _CharT * __s) [inline]</h3>
<p>Set value to contents of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets the value of this string to the value of <i>__s</i>. The data is copied, so there is no dependence on <i>__s</i> once the function returns.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (const _CharT * __s, size_type __n) [inline]</h3>
<p>Set value to a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to use.
<br/>
<i>__n</i> Number of characters to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets the value of this string to the first <i>__n</i> characters of <i>__s</i>. If <i>__n</i> is is larger than the number of available characters in <i>__s</i>, the remainder of <i>__s</i> is used.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (size_type __n, _CharT __c) [inline]</h3>
<p>Set value to multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Length of the resulting string.
<br/>
<i>__c</i> The character to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets the value of this string to <i>__n</i> copies of character <i>__c</i>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::assign (<b>std::initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Set value to an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to assign.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::at (size_type __n) [inline]</h3>
<p>Provides access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read/write reference to the character.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the string. The function throws out_of_range if the check fails. Success results in unsharing the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::at (size_type __n) const [inline]</h3>
<p>Provides access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read-only (const) reference to the character.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the string. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::back () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::back () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the last element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first character in the string. Unshares the string.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::crend()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::rend()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::rend()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const _CharT * <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::c_str () const [inline], [noexcept]</h3>
<p>Return const pointer to null-terminated contents. This is a handle to internal data. Do not modify or dire things may happen.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::capacity () const [inline], [noexcept]</h3>
<p>Returns the total number of characters that the string can hold before needing to allocate more memory.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::push_back()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::shrink_to_fit()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::clear () [inline], [noexcept]</h3>
<p>Erases the string, making it empty.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; int <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::compare (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) const [inline]</h3>
<p>Compare to a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Returns an integer &lt; 0 if this string is ordered before <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if this string is ordered after <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of size() and str.size(). The function then compares the two strings by calling traits::compare(data(), str.data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>Referenced by <b>__gnu_cxx::operator&lt;()</b>, <b>__gnu_cxx::operator&lt;()</b>, <b>__gnu_cxx::operator&lt;()</b>, <b>__gnu_cxx::operator&lt;=()</b>, <b>__gnu_cxx::operator&lt;=()</b>, <b>__gnu_cxx::operator&lt;=()</b>, <b>__gnu_cxx::operator==()</b>, <b>__gnu_cxx::operator==()</b>, <b>__gnu_cxx::operator==()</b>, <b>__gnu_cxx::operator&gt;()</b>, <b>__gnu_cxx::operator&gt;()</b>, <b>__gnu_cxx::operator&gt;()</b>, <b>__gnu_cxx::operator&gt;=()</b>, <b>__gnu_cxx::operator&gt;=()</b>, and <b>__gnu_cxx::operator&gt;=()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; int <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::compare (const _CharT * __s) const</h3>
<p>Compare to a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Returns an integer &lt; 0 if this string is ordered before <i>__s</i>, 0 if their values are equivalent, or &gt; 0 if this string is ordered after <i>__s</i>. Determines the effective length rlen of the strings to compare as the smallest of size() and the length of a string constructed from <i>__s</i>. The function then compares the two strings by calling traits::compare(data(),s,rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>std::min()</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; int <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::compare (size_type __pos, size_type __n, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) const</h3>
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
<p>References <b>__versa_string()</b>, <b>data()</b>, <b>std::min()</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; int <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::compare (size_type __pos, size_type __n1, const _CharT * __s) const</h3>
<p>Compare substring to a C string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character of substring.
<br/>
<i>__n1</i> Number of characters in substring.
<br/>
<i>__s</i> C string to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n1</i> characters starting at <i>__pos</i>. Returns an integer &lt; 0 if the substring is ordered before <i>__s</i>, 0 if their values are equivalent, or &gt; 0 if the substring is ordered after <i>__s</i>. Determines the effective length rlen of the strings to compare as the smallest of the length of the substring and the length of a string constructed from <i>__s</i>. The function then compares the two string by calling traits::compare(substring.data(),s,rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; int <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::compare (size_type __pos, size_type __n1, const _CharT * __s, size_type __n2) const</h3>
<p>Compare substring against a character array.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character of substring.
<br/>
<i>__n1</i> Number of characters in substring.
<br/>
<i>__s</i> character array to compare against.
<br/>
<i>__n2</i> Number of characters of s.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n1</i> characters starting at <i>__pos</i>. Form a string from the first <i>__n2</i> characters of <i>__s</i>. Returns an integer &lt; 0 if this substring is ordered before the string from <i>__s</i>, 0 if their values are equivalent, or &gt; 0 if this substring is ordered after the string from <i>__s</i>. Determines the effective length rlen of the strings to compare as the smallest of the length of the substring and <i>__n2</i>. The function then compares the two strings by calling traits::compare(substring.data(),__s,rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>

<p>NB: __s must have at least n2 characters, <i>\0</i> has no special meaning.</p>
<p>References <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; int <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::compare (size_type __pos1, size_type __n1, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos2, size_type __n2) const</h3>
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
<p>References <b>__versa_string()</b>, <b>data()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::copy (_CharT * __s, size_type __n, size_type __pos = 0) const</h3>
<p>Copy substring into C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to copy value into.
<br/>
<i>__n</i> Number of characters to copy.
<br/>
<i>__pos</i> Index of first character to copy.</p>
<p><b>Returns</b></p>
<p>Number of characters actually copied</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If pos &gt; size().</p>
<p>Copies up to <i>__n</i> characters starting at <i>__pos</i> into the C string <i>s</i>. If <i>__pos</i> is greater than size(), out_of_range is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reverse_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reverse_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const _CharT * <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::data () const [inline], [noexcept]</h3>
<p>Return const pointer to contents. This is a handle to internal data. Do not modify or dire things may happen.</p>
<p>Referenced by <b>compare()</b>, <b>compare()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::compare()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_not_of()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_of()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; bool <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the string is empty. Equivalent to *this == &quot;&quot;.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last character in the string. Unshares the string.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::crbegin()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::rbegin()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::rbegin()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::erase (const_iterator __first, const_iterator __last) [inline]</h3>
<p>Remove a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to remove.
<br/>
<i>__last</i> Iterator referencing the end of the range.</p>
<p><b>Returns</b></p>
<p>Iterator referencing location of first after removal.</p>
<p>Removes the characters in the range [first,last) from this string. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::erase (const_iterator __position) [inline]</h3>
<p>Remove one character.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator referencing the character to remove.</p>
<p><b>Returns</b></p>
<p>iterator referencing same location after removal.</p>
<p>Removes the character at <i>__position</i> from this string. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::erase (size_type __pos = 0, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Remove characters.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to remove (default 0).
<br/>
<i>__n</i> Number of characters to remove (default remainder).</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.</p>
<p>Removes <i>__n</i> characters from this string starting at <i>__pos</i>. The length of the string is reduced by <i>__n</i>. If there are &lt; <i>__n</i> characters to remove, the remainder of the string is truncated. If <i>__p</i> is beyond end of string, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>std::getline()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find (_CharT __c, size_type __pos = 0) const [noexcept]</h3>
<p>Find position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for value of <i>__str</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find (const _CharT * __s, size_type __pos, size_type __n) const</h3>
<p>Find position of a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to search from.
<br/>
<i>__n</i> Number of characters from <i>__s</i> to search for.</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for the first <i>__n</i> characters in <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::find()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find (const _CharT * __s, size_type __pos = 0) const [inline]</h3>
<p>Find position of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for the value of <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_not_of (_CharT __c, size_type __pos = 0) const [noexcept]</h3>
<p>Find position of a different character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character other than <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_not_of (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character not in string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_not_of()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_not_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_not_of (const _CharT * __s, size_type __pos, size_type __n) const</h3>
<p>Find position of a character not in C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from.
<br/>
<i>__n</i> Number of characters from s to consider.</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_not_of (const _CharT * __s, size_type __pos = 0) const [inline]</h3>
<p>Find position of a character not in C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_of (_CharT __c, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for the character <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>

<p>Note: equivalent to find(c, pos).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_of (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the characters of <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_of()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_of (const _CharT * __s, size_type __pos, size_type __n) const</h3>
<p>Find position of a character of C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from.
<br/>
<i>__n</i> Number of characters from s to search for.</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_first_of (const _CharT * __s, size_type __pos = 0) const [inline]</h3>
<p>Find position of a character of C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_not_of (_CharT __c, size_type __pos = <b>npos</b><b>) const</b> [noexcept]<b></b></h3>
<p>Find last position of a different character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character other than <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_not_of (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character not in string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_not_of()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_not_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_not_of (const _CharT * __s, size_type __pos, size_type __n) const</h3>
<p>Find last position of a character not in C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from.
<br/>
<i>__n</i> Number of characters from s to consider.</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_not_of (const _CharT * __s, size_type __pos = <b>npos</b><b>) const</b> [inline]<b></b></h3>
<p>Find last position of a character not in C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_of (_CharT __c, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>

<p>Note: equivalent to rfind(c, pos).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_of (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the characters of <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_of()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_of (const _CharT * __s, size_type __pos, size_type __n) const</h3>
<p>Find last position of a character of C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from.
<br/>
<i>__n</i> Number of characters from s to search for.</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::find_last_of (const _CharT * __s, size_type __pos = <b>npos</b><b>) const</b> [inline]<b></b></h3>
<p>Find last position of a character of C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::front () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::front () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the first element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; allocator_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Return copy of allocator used to construct this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (const_iterator __p, _CharT __c) [inline]</h3>
<p>Insert one character.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing position in string to insert at.
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>Iterator referencing newly inserted char.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts character <i>__c</i> at position referenced by <i>__p</i>. If adding character causes the length to exceed max_size(), length_error is thrown. If <i>__p</i> is beyond end of string, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (const_iterator __p, _InputIterator __beg, _InputIterator __end) [inline]</h3>
<p>Insert a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Const_iterator referencing location in string to insert at.
<br/>
<i>__beg</i> Start of range.
<br/>
<i>__end</i> End of range.</p>
<p><b>Returns</b></p>
<p>Iterator referencing the first inserted char.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts characters in range [beg,end). If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (const_iterator __p, size_type __n, _CharT __c) [inline]</h3>
<p>Insert multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Const_iterator referencing location in string to insert at.
<br/>
<i>__n</i> Number of characters to insert
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>Iterator referencing the first inserted char.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts <i>__n</i> copies of character <i>__c</i> starting at the position referenced by iterator <i>__p</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (const_iterator __p, <b>std::initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Insert an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Const_iterator referencing location in string to insert at.
<br/>
<i>__l</i> The initializer_list of characters to insert.</p>
<p><b>Returns</b></p>
<p>Iterator referencing the first inserted char.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (size_type __pos, const _CharT * __s) [inline]</h3>
<p>Insert a C string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator referencing location in string to insert at.
<br/>
<i>__s</i> The C string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.</p>
<p>Inserts the first <i>__n</i> characters of <i>__s</i> starting at <i>__pos</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos</i> is beyond end(), out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (size_type __pos, const _CharT * __s, size_type __n) [inline]</h3>
<p>Insert a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator referencing location in string to insert at.
<br/>
<i>__s</i> The C string to insert.
<br/>
<i>__n</i> The number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.</p>
<p>Inserts the first <i>__n</i> characters of <i>__s</i> starting at <i>__pos</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos</i> is beyond end(), out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (size_type __pos, size_type __n, _CharT __c) [inline]</h3>
<p>Insert multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index in string to insert at.
<br/>
<i>__n</i> Number of characters to insert
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.</p>
<p>Inserts <i>__n</i> copies of character <i>__c</i> starting at index <i>__pos</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos</i> &gt; length(), out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (size_type __pos1, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
<p>Insert value of a string.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Iterator referencing location in string to insert at.
<br/>
<i>__str</i> The string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts value of <i>__str</i> starting at <i>__pos1</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::insert (size_type __pos1, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos2, size_type __n) [inline]</h3>
<p>Insert a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Iterator referencing location in string to insert at.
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
<i>std::out_of_range</i> If <i>__pos1</i> &gt; size() or <i>__pos2</i> &gt; <i>__str.size()</i>.</p>
<p>Starting at <i>__pos1</i>, insert <i>__n</i> character of <i>__str</i> beginning with <i>__pos2</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos1</i> is beyond the end of this string or <i>__pos2</i> is beyond the end of <i>__str</i>, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::length () const [inline], [noexcept]</h3>
<p>Returns the number of characters in the string, not including any null-termination.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the size() of the largest possible string.</p>
<p>Referenced by <b>std::getline()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator+= (_CharT __c) [inline]</h3>
<p>Append a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator+= (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
<p>Append a string to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator+= (const _CharT * __s) [inline]</h3>
<p>Append a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator+= (<b>std::initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Append an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to be appended.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator= (<b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp;&amp; __str) [inline], [noexcept]</h3>
<p>String move assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p>
<p>The contents of <i>__str</i> are moved into this string (without copying). <i>__str</i> is a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator= (_CharT __c) [inline]</h3>
<p>Set value to string of length 1.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Source character.</p>
<p>Assigning to a character makes this string length 1 and (*this)[0] == <i>__c</i>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator= (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
<p>Assign the value of <i>str</i> to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator= (const _CharT * __s) [inline]</h3>
<p>Copy contents of <i>__s</i> into this string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Source null-terminated string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator= (<b>std::initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Set value to string constructed from initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> std::initializer_list.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator[] (size_type __pos) const [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) reference to the character.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().)</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::back()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::back()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::front()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::front()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; reference <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::operator[] (size_type __pos) [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read/write reference to the character.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().) Unshares the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::pop_back () [inline]</h3>
<p>Remove the last character. The string must be non-empty.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::push_back (_CharT __c) [inline]</h3>
<p>Append a single character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to append.</p>
<p>Referenced by <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::operator+=()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reverse_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; reverse_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rbegin () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to the last character in the string. Iteration is done in reverse element order. Unshares the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const_reverse_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; reverse_iterator <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rend () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to one before the first character in the string. Iteration is done in reverse element order. Unshares the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (const_iterator __i1, const_iterator __i2, _InputIterator __k1, _InputIterator __k2) [inline]</h3>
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
<p>Removes the characters in the range [i1,i2). In place, characters in the range [k1,k2) are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (const_iterator __i1, const_iterator __i2, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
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
<p>Removes the characters in the range [i1,i2). In place, the value of <i>__str</i> is inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (const_iterator __i1, const_iterator __i2, const _CharT * __s) [inline]</h3>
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
<p>Removes the characters in the range [i1,i2). In place, the characters of <i>__s</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (const_iterator __i1, const_iterator __i2, const _CharT * __s, size_type __n) [inline]</h3>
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
<p>Removes the characters in the range [i1,i2). In place, the first <i>n</i> characters of <i>__s</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (const_iterator __i1, const_iterator __i2, size_type __n, _CharT __c) [inline]</h3>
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
<p>Removes the characters in the range [i1,i2). In place, <i>__n</i> copies of <i>__c</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (const_iterator __i1, const_iterator __i2, <b>std::initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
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
<p>Removes the characters in the range [i1,i2). In place, characters in the range [k1,k2) are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (size_type __pos, size_type __n, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str) [inline]</h3>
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
<p><i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [pos,pos+n) from this string. In place, the value of <i>__str</i> is inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of the result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::append()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (size_type __pos, size_type __n1, const _CharT * __s) [inline]</h3>
<p>Replace characters with value of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__s</i> C string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> &gt; size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [pos,pos + n1) from this string. In place, the characters of <i>__s</i> are inserted. If <i>pos</i> is beyond end of string, out_of_range is thrown. If the length of result exceeds max_size(), length_error is thrown. <br/> The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (size_type __pos, size_type __n1, const _CharT * __s, size_type __n2) [inline]</h3>
<p>Replace characters with value of a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__s</i> C string to insert.
<br/>
<i>__n2</i> Number of characters from <i>__s</i> to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos1</i> &gt; size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [pos,pos + n1) from this string. In place, the first <i>__n2</i> characters of <i>__s</i> are inserted, or all of <i>__s</i> if <i>__n2</i> is too large. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (size_type __pos, size_type __n1, size_type __n2, _CharT __c) [inline]</h3>
<p>Replace characters with multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__n2</i> Number of characters to insert.
<br/>
<i>__c</i> Character to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> &gt; size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [pos,pos + n1) from this string. In place, <i>__n2</i> copies of <i>__c</i> are inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> &amp; <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::replace (size_type __pos1, size_type __n1, const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos2, size_type __n2) [inline]</h3>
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
<p><i>std::out_of_range</i> If <i>__pos1</i> &gt; size() or <i>__pos2</i> &gt; str.size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [pos1,pos1 + n) from this string. In place, the value of <i>__str</i> is inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of the result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::reserve (size_type __res_arg = 0) [inline]</h3>
<p>Attempt to preallocate enough memory for specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__res_arg</i> Number of characters required.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If <i>__res_arg</i> exceeds max_size().</p>
<p>This function attempts to reserve enough memory for the string to hold the specified number of characters. If the number requested is more than max_size(), length_error is thrown.</p>

<p>The advantage of this function is that if optimal code is a necessity and the user can determine the string length that will be required, the user can reserve the memory in advance, and thus prevent a possible reallocation of memory and copying of string data.</p>
<p>Referenced by <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::shrink_to_fit()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::resize (size_type __n) [inline]</h3>
<p>Resizes the string to the specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters the string should contain.</p>
<p>This function will resize the string to the specified length. If the new size is smaller than the string's current size the string is truncated, otherwise the string is extended and new characters are default-constructed. For basic types such as char, this means setting them to 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::resize (size_type __n, _CharT __c)</h3>
<p>Resizes the string to the specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters the string should contain.
<br/>
<i>__c</i> Character to fill any new elements.</p>
<p>This function will resize the string to the specified number of characters. If the number is smaller than the string's current size the string is truncated, otherwise the string is extended and new elements are set to <i>__c</i>.</p>
<p>References <b>append()</b>, and <b>size()</b>.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::resize()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rfind (_CharT __c, size_type __pos = <b>npos</b><b>) const</b> [noexcept]<b></b></h3>
<p>Find last position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rfind (const <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for value of <i>__str</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_of()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::rfind()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::rfind()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rfind (const _CharT * __s, size_type __pos, size_type __n) const</h3>
<p>Find last position of a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to search back from.
<br/>
<i>__n</i> Number of characters from s to search for.</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for the first <i>__n</i> characters in <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>References <b>std::min()</b>, <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::rfind (const _CharT * __s, size_type __pos = <b>npos</b><b>) const</b> [inline]<b></b></h3>
<p>Find last position of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to start search at (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for the value of <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::shrink_to_fit () [inline], [noexcept]</h3>
<p>A non-binding request to reduce capacity() to size().</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the number of characters in the string, not including any null-termination.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::append()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::append()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::at()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::at()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::back()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::back()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::cend()</b>, <b>compare()</b>, <b>compare()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::compare()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::empty()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::end()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::end()</b>, <b>find()</b>, <b>find()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find()</b>, <b>find_first_not_of()</b>, <b>find_first_not_of()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_not_of()</b>, <b>find_first_of()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find_first_of()</b>, <b>find_last_not_of()</b>, <b>find_last_not_of()</b>, <b>find_last_of()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::find_last_of()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::insert()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::operator+()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator[]()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator[]()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::pop_back()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::push_back()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::replace()</b>, <b>resize()</b>, <b>rfind()</b>, <b>rfind()</b>, and <b>__gnu_cxx::__versa_string&lt; char &gt;::shrink_to_fit()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; <b>__versa_string</b> <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::substr (size_type __pos = 0, size_type __n = <b>npos</b><b>) const</b> [inline]<b></b></h3>
<p>Get a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character (default 0).
<br/>
<i>__n</i> Number of characters in substring (default remainder).</p>
<p><b>Returns</b></p>
<p>The new string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If pos &gt; size().</p>
<p>Construct and return a new string using the <i>__n</i> characters starting at <i>__pos</i>. If the string is too short, use the remainder of the characters. If <i>__pos</i> is beyond the end of the string, out_of_range is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; void <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::swap (<b>__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt; &amp; __s) [inline], [noexcept]</h3>
<p>Swap contents with another string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String to swap with.</p>
<p>Exchanges the contents of this string with that of <i>__s</i> in constant time.</p>
<p>Referenced by <b>__gnu_cxx::__versa_string&lt; char &gt;::assign()</b>, <b>__gnu_cxx::__versa_string&lt; char &gt;::operator=()</b>, and <b>__gnu_cxx::swap()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc, template&lt; typename, typename, typename &gt; class _Base&gt; const size_type <b>__gnu_cxx::__versa_string</b>&lt; _CharT, _Traits, _Alloc, _Base &gt;::npos [static]</h3>
<p>Value returned by various member functions when they fail.</p>
<p>Referenced by <b>find()</b>, <b>find()</b>, <b>find_first_not_of()</b>, <b>find_first_not_of()</b>, <b>find_first_of()</b>, <b>find_last_not_of()</b>, <b>find_last_not_of()</b>, <b>find_last_of()</b>, <b>rfind()</b>, and <b>rfind()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
